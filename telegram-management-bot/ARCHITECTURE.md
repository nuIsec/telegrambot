# Architecture Guide

## 1. High-Level Layers

```text
Telegram User / Admin
        │
        ▼ (HTTPS Bot API Updates)
app/bot.py + app/middlewares/
  ├── StructuredLoggingMiddleware (redacts secrets & avoids file payloads)
  ├── ThrottlingMiddleware (sliding-window RPM + duplicate callback debounce)
  └── AuthorizationMiddleware (resolves ActorContext, enforces block & maintenance)
        │
        ▼
app/handlers/ + app/keyboards/ + app/utils/callbacks.py
        │
        ├── AccountService ──▶ SessionEncryptor (AES-256-GCM) ──▶ MySQL (encrypted_session)
        ├── InMemoryFileService ──▶ io.BytesIO (RAM only) ──▶ InMemoryBufferStore (TTL RAM)
        ├── ExtractionService ──▶ TelethonMTProtoAdapter ──▶ InMemoryBufferStore (RAM)
        ├── ChannelService ──▶ TelethonMTProtoAdapter ──▶ MySQL (channels metadata)
        └── InvitationService ──▶ JobService (Semaphore) ──▶ MySQL (jobs + aggregate summary)
```

## 2. Module Responsibilities

- `app/config.py`: Loads and validates environment variables at startup; redacts secrets from `__repr__`.
- `app/security/`:
  - `encryption.py`: AES-256-GCM encryption bound to `owner_telegram_id` via AAD.
  - `validation.py`: Regex ID checks, channel reference normalization, binary magic-byte rejection, UTF-8 text verification.
  - `permissions.py`: `ADMIN_ID` verification, active user gate, ownership checks (`require_ownership`).
- `app/services/`:
  - `telegram_client.py`: Stateless per-call `TelethonMTProtoAdapter` using `StringSession` (zero `.session` files).
  - `file_service.py`: In-memory `.csv`/`.txt` stream parser and `InMemoryBufferStore` with automatic TTL eviction.
  - `account_service.py`: HMAC-SHA256 portal challenge links, session verification, reconnect, and disconnect wipe.
  - `extraction_service.py`: Authorized participant retrieval respecting group privacy settings.
  - `channel_service.py`: Admin and `can_invite_users` verification via MTProto before saving destination metadata.
  - `invitation_service.py`: Consent-confirmed bounded invitation runner and opt-in invite link generator.
  - `job_service.py`: Bounded `asyncio.Semaphore` worker pool with per-user concurrency lock and cancellation events.
  - `user_service.py`: Multi-user workspace registration, settings, blocking, maintenance toggle, and health metrics.
- `app/database/`:
  - `models.py`: SQLAlchemy 2.0 ORM definitions and DTOs.
  - `session.py`: Async MySQL engine/session maker and parameterized `MetadataRepository`.

## 3. In-Memory File-Processing Pipeline

1. Bot receives `Message.document` and calls `bot.download(doc, destination=io.BytesIO())`.
2. `validate_uploaded_file_metadata` checks `.csv`/`.txt` extension and declared byte size.
3. `validate_in_memory_payload` checks actual byte length, blocks binary magic headers (`PK\x03\x04`, `SQLite format 3`, `%PDF-`, `\x7fELF`, null bytes), and decodes UTF-8.
4. `InMemoryFileService` extracts integer IDs, deduplicates, counts invalid/empty lines, stores only validated `int` IDs in `InMemoryBufferStore`, and closes/clears `BytesIO` & `StringIO` inside `finally:`.
5. Only aggregate counts (`total_encountered`, `valid_count`, `duplicate_count`, `invalid_count`) are persisted to `job_results_summary`.

## 4. Job Lifecycle & Concurrency

States: `created` -> `waiting` -> `running` -> (`completed` | `partially_completed` | `failed` | `cancelled`).

- Each user is limited to 1 active running/waiting job at a time (`JobLimitError`).
- Global execution is bounded by `asyncio.Semaphore(MAX_CONCURRENT_JOBS)`.
- Cancellation triggers an `asyncio.Event` and `Task.cancel()`, ensuring immediate loop exit and RAM buffer cleanup.

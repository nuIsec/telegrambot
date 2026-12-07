# Security Architecture & Safeguards

## 1. Authentication Security (No In-Chat Secrets)
- **Bot vs MTProto Separation**: `BOT_TOKEN` authenticates the bot interface (`aiogram`), while user MTProto sessions (`Telethon StringSession`) are authenticated via an out-of-band HTTPS login portal.
- **No Chat OTPs or 2FA**: The bot never prompts users to type Telegram login codes or 2FA passwords inside chat messages.
- **Signed Short-Lived Auth Links**: `AccountService.create_auth_portal_link()` issues single-use, TTL-bounded (`SESSION_AUTH_TTL_SECONDS`, default 300s) URLs signed with `HMAC-SHA256(SESSION_AUTH_SECRET, "{user_id}:{exp}:{state}")` to prevent CSRF and cross-user replay.

## 2. Session Encryption at Rest
- Persistent `StringSession` tokens are encrypted with **AES-256-GCM** (`app/security/encryption.py`).
- Each record uses a fresh 96-bit `os.urandom(12)` nonce and binds `owner_telegram_id` into GCM Associated Authenticated Data (`tg_session:{owner_telegram_id}`), preventing ciphertext transplantation between users.
- `ENCRYPTION_KEY` is loaded strictly from environment configuration—never hardcoded or stored in MySQL.

## 3. Authorization & Multi-User Isolation
- **Single Admin Gate (`ADMIN_ID`)**: Every admin command (`/admin`, `/users`, `/ban`, `/unban`, `/maintenance`, `/health`, `/broadcast`, `/stats`) and every `adm:*` / `menu:admin` callback independently calls `require_admin(actor, settings.admin_id)`. Hiding buttons is purely cosmetic; server-side enforcement is mandatory.
- **IDOR Prevention**: `require_ownership(actor, resource)` verifies `resource.owner_telegram_id == actor.telegram_user_id` before viewing/cancelling jobs or selecting/removing channels.

## 4. File-Processing Security
- **Zero Persistent Storage**: Documents are read into `io.BytesIO`, validated against binary magic prefixes (`SQLite format 3`, `PK`, `ELF`, `MZ`, `%PDF-`) and null bytes, decoded safely, and immediately released in `finally:` blocks.
- **Bounded Resources**: `MAX_FILE_SIZE_MB` and `MAX_RECORDS_PER_FILE` prevent memory exhaustion.

## 5. Rate Limiting & Abuse Prevention
- **Sliding-Window Throttler**: Limits updates per user (`RATE_LIMIT_REQUESTS_PER_MINUTE`).
- **Callback Debounce**: Blocks duplicate rapid callback clicks within 0.8s.
- **Telegram Rate-Limit Compliance**: Invitations enforce `MIN_OPERATION_DELAY_SECONDS`, cap batch size (`INVITATION_BATCH_LIMIT`), stop cleanly on `FloodWait`, and never rotate accounts or retry rejected privacy operations.

## 6. Secret Redaction & Audit Logging
- `RedactingFilter` scrubs bot tokens, MySQL passwords, 32-hex API hashes, bearer tokens, and `token=`/`secret=`/`password=` pairs from all logs.
- `audit_logs` records security-relevant actions (`account_link`, `account_disconnect`, `channel_verify`, `invitation_start`, `admin_block_toggle`, `admin_maintenance`) without sensitive payloads.

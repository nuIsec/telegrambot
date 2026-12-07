# Advanced Telegram Account & Channel Management Bot

A production-oriented, security-hardened, Telegram-bot-controlled platform for managing authorized MTProto accounts, processing CSV/TXT user ID lists strictly in memory, verifying channel administrator permissions, and running bounded, consent-based invitation workflows.

## Key Features

- **100% Telegram Bot Controlled**: All workflows operate via `/start`, commands, inline keyboards, pagination, and confirmation dialogs—zero terminal interaction required for end users.
- **Strict No-File-Storage Policy**: Uploaded `.csv` and `.txt` files are streamed directly into `io.BytesIO` in RAM, validated, deduplicated, and purged immediately. No `uploads/` folder, temp files, or DB file blobs ever exist.
- **Encrypted MTProto Sessions**: Uses Telethon `StringSession` encrypted at rest with **AES-256-GCM** and per-user Associated Authenticated Data (`AAD`). Login codes and 2FA passwords are never requested in bot chat.
- **Consent-Based Invitations**: Requires verified channel admin & `can_invite_users` rights, explicit user consent confirmation, bounded batch sizes, safe pacing delays, and official Telegram opt-in invite link generation.
- **Multi-User Isolation & Admin Panel**: Strict per-user workspace isolation (`owner_telegram_id` checks) and an `ADMIN_ID`-protected dashboard for monitoring, user blocking, maintenance mode, and redacted audit logs.

## Technology Stack

- **Python**: 3.11+
- **Bot API**: `aiogram >= 3.13`
- **MTProto**: `telethon >= 1.37` (RAM-only `StringSession`)
- **Database**: MySQL / MariaDB via `SQLAlchemy 2.0` + `aiomysql`
- **Security**: `cryptography` (AES-256-GCM), `pydantic`, HMAC-SHA256 portal tokens, structured log redaction
- **Testing**: `pytest` / `unittest`

## Hosting & Quick Start

- **Language / Runtime**: **Python 3.11+** (do not select Node.js or PHP for the bot backend; see `runtime.txt`, `.python-version`, `Procfile`, and `Dockerfile`).
- **Build Method**: **Server-side build** (`pip install -r requirements.txt` on the hosting server; start command: `python3 -m app.main`).

1. Copy `.env.example` to `.env` (or add the variables in your hosting environment panel) and fill in `BOT_USERNAME`, `BOT_TOKEN`, `ADMIN_ID`, `TELEGRAM_API_ID`, `TELEGRAM_API_HASH`, MySQL credentials, `ENCRYPTION_KEY`, and `SESSION_AUTH_SECRET`.
2. Generate an AES-256-GCM key:
   ```bash
   python3 -c "import os, base64; print(base64.urlsafe_b64encode(os.urandom(32)).decode())"
   ```
3. Install dependencies on the server:
   ```bash
   python3 -m pip install --upgrade pip && python3 -m pip install -r requirements.txt
   ```
4. Apply `app/database/migrations/001_initial_schema.sql` to MySQL/MariaDB.
5. Start the bot:
   ```bash
   python3 -m app.main
   ```

See `DEPLOYMENT.md` for full PaaS (Render/Railway/Dokploy/cPanel), VPS (`systemd`), and Docker hosting settings.

## Documentation Index

- `SOURCE_ANALYSIS.md` — Deep audit of `bd71zone.py` and `main.py`
- `ARCHITECTURE.md` — Module boundaries, RAM pipeline, DB design, and job lifecycle
- `SECURITY.md` — Cryptography, RBAC, redaction, and threat mitigations
- `COMMANDS.md` — Complete user and admin command reference
- `BUTTONS_AUDIT.md` — Central callback registry verification matrix
- `NO_FILE_STORAGE_AUDIT.md` — Proof and test evidence of zero disk/DB file persistence
- `DEPLOYMENT.md` — Linux/VPS production deployment and troubleshooting guide

## Known Limitations

- **Unfinished Jobs on Restart**: Because uploaded documents and extracted ID buffers live strictly in RAM, restarting the bot process clears any pending in-memory ID buffers or running tasks (metadata status remains in MySQL).
- **Shared Hosting Constraints**: Shared hosting environments that kill long-running Python processes cannot run `aiogram` polling; use a VPS, container, or systemd service.
- **Python Memory Semantics**: Clearing references and closing `io.BytesIO` promptly reclaims heap memory, though CPython does not guarantee physical OS-level RAM zeroing.

# Hosting & Deployment Guide

## 1. Hosting Control Panel Configuration (Quick Summary)

Use these exact settings when configuring your hosting provider (Render, Railway, Dokploy, Coolify, DigitalOcean App Platform, CloudPanel, cPanel Python App, or VPS):

| Hosting Setting | Value to Configure | Notes |
| --- | --- | --- |
| **Language / Runtime** | **Python (`3.11+` / `3.11.9`)** | Select **Python**, **not** Node.js or PHP (`runtime.txt` and `.python-version` pin `3.11.9`). *(Only the optional root preview UI uses Node.js; the Telegram bot itself is 100% Python.)* |
| **Build Method** | **Hosted on Server (Server-side Build)** | Let the hosting server pull the code and install dependencies remotely using `requirements.txt` or `Dockerfile`. Do **not** upload a local `.venv`. |
| **Source / Root Directory** | `telegram-management-bot` | Use `telegram-management-bot` if deploying from the monorepo root, or `.` if uploading the bot folder alone. |
| **Build Command (Server-side)** | `python3 -m pip install --upgrade pip && python3 -m pip install -r requirements.txt` | Runs on the hosting server during deploy. If your host isolates virtualenvs, use `python3.11 -m venv .venv && .venv/bin/pip install --upgrade pip && .venv/bin/pip install -r requirements.txt`. |
| **Start Command** | `python3 -m app.main` | Or `.venv/bin/python -m app.main` if using a virtualenv. Defined in `Procfile` as `worker: python3 -m app.main`. |
| **Service / Process Type** | **Background Worker (Long-Running Process)** | `aiogram` uses persistent long polling; avoid PHP-only shared hosting or serverless functions that kill background loops. |
| **Database** | **MySQL 8.0+ / MariaDB 10.6+** | Metadata-only schema (`app/database/migrations/001_initial_schema.sql`). |

---

## 2. Environment Variables Setup (`.env` / Hosting Env Panel)

Obtain your bot credentials from **@BotFather** (`/newbot`) and MTProto credentials from **https://my.telegram.org**, then copy `.env.example` to `.env` on the server (or add the same keys in your hosting dashboard's **Environment Variables** tab):

```env
APP_ENV=production
APP_DEBUG=false
APP_VERSION=1.0.0

# Telegram Bot API (@BotFather)
BOT_USERNAME=your_bot_username_bot
BOT_TOKEN=123456789:REPLACE_WITH_BOTFATHER_TOKEN

# Your Numeric Telegram User ID (@userinfobot)
ADMIN_ID=123456789

# Telegram MTProto API (https://my.telegram.org)
TELEGRAM_API_ID=1234567
TELEGRAM_API_HASH=REPLACE_WITH_32_CHAR_API_HASH

# MySQL / MariaDB
DATABASE_HOST=localhost
DATABASE_PORT=3306
DATABASE_NAME=telegram_mgmt_bot
DATABASE_USER=tg_bot_user
DATABASE_PASSWORD=REPLACE_WITH_STRONG_DB_PASSWORD

# 32-byte URL-safe Base64 AES-256-GCM key
ENCRYPTION_KEY=REPLACE_WITH_BASE64_32_BYTE_KEY

# Out-of-band HTTPS Authentication Portal
SESSION_AUTH_BASE_URL=https://auth.example.com
SESSION_AUTH_SECRET=REPLACE_WITH_LONG_RANDOM_SECRET
SESSION_AUTH_TTL_SECONDS=300
```

Generate `ENCRYPTION_KEY` directly on the server shell (or any Python 3.11 terminal):

```bash
python3 -c "import os, base64; print(base64.urlsafe_b64encode(os.urandom(32)).decode())"
```

> **Security Rule**: Never commit `.env` to Git. Keep `BOT_TOKEN`, `TELEGRAM_API_HASH`, `DATABASE_PASSWORD`, `ENCRYPTION_KEY`, and `SESSION_AUTH_SECRET` strictly in server environment variables or a root-owned `.env` file (`chmod 600 .env`).

---

## 3. Option A — Managed PaaS / Control Panel (Server-Side Build)

Applies to **Render (Background Worker), Railway, Fly.io, Heroku, Coolify, Dokploy, CloudPanel, cPanel Setup Python App**:

1. Connect your repository (or upload the `telegram-management-bot/` directory to the host).
2. Set **Language / Runtime** to **Python 3.11** (auto-detected via `runtime.txt` and `.python-version`).
3. Set **Build Method** to **Build on Server / Server-side Build** (or **Dockerfile** using the included `Dockerfile`).
4. Set **Root Directory** to `telegram-management-bot` (if deploying from the parent repo).
5. Set **Build Command** to:
   ```bash
   python3 -m pip install --upgrade pip && python3 -m pip install -r requirements.txt
   ```
6. Set **Start Command** to:
   ```bash
   python3 -m app.main
   ```
7. Provision a **MySQL 8.0+ / MariaDB 10.6+** database and apply the initial schema once:
   ```bash
   mysql -h "$DATABASE_HOST" -P "$DATABASE_PORT" -u "$DATABASE_USER" -p"$DATABASE_PASSWORD" "$DATABASE_NAME" < app/database/migrations/001_initial_schema.sql
   ```
8. Add all variables from Section 2 (`BOT_USERNAME`, `BOT_TOKEN`, `ADMIN_ID`, `TELEGRAM_API_ID`, `TELEGRAM_API_HASH`, `DATABASE_*`, `ENCRYPTION_KEY`, `SESSION_AUTH_*`) in the host's **Environment Variables** section and trigger **Deploy**.

---

## 4. Option B — Linux VPS / Dedicated Server (SSH + Systemd)

1. **Install Python 3.11+ & MySQL client** on the server:
   ```bash
   sudo apt update && sudo apt install -y python3.11 python3.11-venv python3-pip mysql-server
   ```
2. **Place the project on the server** (e.g., `/opt/telegram-management-bot`) and create the virtualenv on the server:
   ```bash
   cd /opt/telegram-management-bot
   python3.11 -m venv .venv
   .venv/bin/pip install --upgrade pip
   .venv/bin/pip install -r requirements.txt
   ```
3. **Create `.env` on the server**:
   ```bash
   cp .env.example .env
   chmod 600 .env
   nano .env   # Fill BOT_USERNAME, BOT_TOKEN, ADMIN_ID, TELEGRAM_API_ID, TELEGRAM_API_HASH, DB & encryption keys
   ```
4. **Create database & apply schema**:
   ```bash
   mysql -u root -p -e "CREATE DATABASE telegram_mgmt_bot CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
   mysql -u root -p telegram_mgmt_bot < app/database/migrations/001_initial_schema.sql
   ```
5. **Run as a persistent `systemd` service** (`/etc/systemd/system/tg-mgmt-bot.service`):
   ```ini
   [Unit]
   Description=Telegram Account & Channel Management Bot
   After=network.target mysql.service

   [Service]
   Type=simple
   User=tgbot
   WorkingDirectory=/opt/telegram-management-bot
   EnvironmentFile=/opt/telegram-management-bot/.env
   ExecStart=/opt/telegram-management-bot/.venv/bin/python -m app.main
   Restart=always
   RestartSec=5

   [Install]
   WantedBy=multi-user.target
   ```
   Enable, start, and monitor logs:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable --now tg-mgmt-bot
   sudo journalctl -u tg-mgmt-bot -f
   ```

---

## 5. Option C — Server-Side Docker Build

If your hosting server builds from `Dockerfile`:
```bash
docker build -t tg-mgmt-bot ./telegram-management-bot
docker run -d --name tg-mgmt-bot --restart unless-stopped --env-file ./telegram-management-bot/.env tg-mgmt-bot
```

---

## 6. Verification & Troubleshooting

- Run automated unit tests directly on the server before starting:
  ```bash
  PYTHONPATH=. python3 -m unittest discover -s app/tests -t . -v
  ```
- **`ConfigurationError` on startup**: Check that `BOT_TOKEN` contains `:`, `BOT_USERNAME` uses only 3–32 alphanumeric/underscore characters, `ENCRYPTION_KEY` decodes to 32 bytes, and `SESSION_AUTH_BASE_URL` uses `https://` when `APP_ENV=production`.
- **Database connection failure**: Verify `DATABASE_HOST`, `DATABASE_PORT`, user grants, and `utf8mb4` database collation.
- **Bot not responding in Telegram**: Verify `BOT_TOKEN` matches `@BotFather`, no other instance is polling the same token simultaneously, and send `/start` in Telegram.

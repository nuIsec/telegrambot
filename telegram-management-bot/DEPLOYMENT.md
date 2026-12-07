# Deployment Guide

## 1. Prerequisites
- Linux VPS or container supporting persistent Python 3.11+ processes (note: traditional PHP-only shared hosting that terminates background processes is not suitable for long-polling bots).
- MySQL 8.0+ or MariaDB 10.6+.
- Telegram Bot Token from `@BotFather` and MTProto API credentials (`TELEGRAM_API_ID`, `TELEGRAM_API_HASH`) from `https://my.telegram.org`.

## 2. Python Environment & Dependencies
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Environment Configuration
```bash
cp .env.example .env
# Generate a 32-byte URL-safe base64 key for AES-256-GCM:
python3 -c "import os, base64; print(base64.urlsafe_b64encode(os.urandom(32)).decode())"
```
Populate `BOT_TOKEN`, `ADMIN_ID`, `TELEGRAM_API_ID`, `TELEGRAM_API_HASH`, `DATABASE_*`, `ENCRYPTION_KEY`, `SESSION_AUTH_BASE_URL` (HTTPS), and `SESSION_AUTH_SECRET` inside `.env`.

## 4. Database Setup & Migrations
Create the database and apply the schema:
```bash
mysql -u root -p -e "CREATE DATABASE telegram_mgmt_bot CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
mysql -u root -p telegram_mgmt_bot < app/database/migrations/001_initial_schema.sql
```

## 5. Running the Bot (Systemd Service)
Create `/etc/systemd/system/tg-mgmt-bot.service`:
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
Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now tg-mgmt-bot
sudo journalctl -u tg-mgmt-bot -f
```

## 6. Verification & Troubleshooting
- Run automated tests before deploying:
  ```bash
  PYTHONPATH=. python3 -m unittest discover -s app/tests -t . -v
  ```
- **Startup `ConfigurationError`**: Ensure `ENCRYPTION_KEY` decodes to 32 bytes and `SESSION_AUTH_BASE_URL` uses `https://` when `APP_ENV=production`.
- **Database Ping Failure**: Verify `DATABASE_HOST`, `DATABASE_PORT`, credentials, and `utf8mb4` collation.

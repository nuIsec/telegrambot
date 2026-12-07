"""Application configuration with strict startup validation and secret redaction."""

from __future__ import annotations

import base64
import os
import re
from dataclasses import dataclass, field
from typing import Mapping
from urllib.parse import urlparse


BOT_USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,32}$")


class ConfigurationError(ValueError):
    """Raised when required environment configuration is missing or invalid."""


def _parse_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _parse_int(env: Mapping[str, str], key: str, default: int | None = None, minimum: int = 1, maximum: int | None = None) -> int:
    raw = env.get(key, "").strip()
    if not raw:
        if default is not None:
            return default
        raise ConfigurationError(f"Missing required integer configuration variable: {key}")
    try:
        parsed = int(raw)
    except ValueError as exc:
        raise ConfigurationError(f"Configuration variable {key} must be an integer.") from exc
    if parsed < minimum:
        raise ConfigurationError(f"Configuration variable {key} must be >= {minimum}.")
    if maximum is not None and parsed > maximum:
        raise ConfigurationError(f"Configuration variable {key} must be <= {maximum}.")
    return parsed


def _require_str(env: Mapping[str, str], key: str) -> str:
    val = env.get(key, "").strip()
    if not val:
        raise ConfigurationError(f"Missing required configuration variable: {key}")
    return val


@dataclass(frozen=True, repr=False)
class Settings:
    """Validated runtime settings. Secrets are excluded from repr output."""

    app_env: str = "production"
    app_debug: bool = False
    app_version: str = "1.0.0"

    bot_username: str = ""
    bot_token: str = ""
    admin_id: int = 0

    telegram_api_id: int = 0
    telegram_api_hash: str = ""

    database_host: str = "localhost"
    database_port: int = 3306
    database_name: str = ""
    database_user: str = ""
    database_password: str = ""

    encryption_key: str = ""

    max_file_size_mb: int = 10
    max_records_per_file: int = 50_000
    max_concurrent_jobs: int = 3
    rate_limit_requests_per_minute: int = 30
    invitation_batch_limit: int = 25
    min_operation_delay_seconds: int = 3

    log_level: str = "INFO"

    session_auth_base_url: str = "https://auth.example.com"
    session_auth_secret: str = ""
    session_auth_ttl_seconds: int = 300

    # Non-secret derived limits
    max_file_size_bytes: int = field(init=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "max_file_size_bytes", self.max_file_size_mb * 1024 * 1024)

    def __repr__(self) -> str:
        return (
            f"Settings(app_env={self.app_env!r}, app_debug={self.app_debug!r}, "
            f"bot_username={self.bot_username!r}, admin_id={self.admin_id!r}, "
            f"database_host={self.database_host!r}, database_name={self.database_name!r}, "
            f"max_file_size_mb={self.max_file_size_mb!r}, max_concurrent_jobs={self.max_concurrent_jobs!r})"
        )

    @property
    def database_url(self) -> str:
        """Async MySQL/MariaDB SQLAlchemy connection string."""
        return (
            f"mysql+aiomysql://{self.database_user}:{self.database_password}"
            f"@{self.database_host}:{self.database_port}/{self.database_name}?charset=utf8mb4"
        )

    @property
    def sync_database_url(self) -> str:
        """Sync PyMySQL connection string for Alembic/migrations."""
        return (
            f"mysql+pymysql://{self.database_user}:{self.database_password}"
            f"@{self.database_host}:{self.database_port}/{self.database_name}?charset=utf8mb4"
        )

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None) -> "Settings":
        """Load and validate configuration from environment variables."""
        source = os.environ if env is None else env

        app_env = source.get("APP_ENV", "production").strip().lower() or "production"
        app_debug = _parse_bool(source.get("APP_DEBUG"), default=False)
        app_version = source.get("APP_VERSION", "1.0.0").strip() or "1.0.0"

        raw_bot_username = source.get("BOT_USERNAME", "").strip().lstrip("@")
        if raw_bot_username and not BOT_USERNAME_RE.match(raw_bot_username):
            raise ConfigurationError(
                "BOT_USERNAME must be 3-32 alphanumeric or underscore characters (without '@')."
            )

        bot_token = _require_str(source, "BOT_TOKEN")
        if ":" not in bot_token:
            raise ConfigurationError("BOT_TOKEN format is invalid.")

        admin_id = _parse_int(source, "ADMIN_ID", minimum=1)
        telegram_api_id = _parse_int(source, "TELEGRAM_API_ID", minimum=1)
        telegram_api_hash = _require_str(source, "TELEGRAM_API_HASH")
        if len(telegram_api_hash) < 16:
            raise ConfigurationError("TELEGRAM_API_HASH appears malformed.")

        database_host = source.get("DATABASE_HOST", "localhost").strip() or "localhost"
        database_port = _parse_int(source, "DATABASE_PORT", default=3306, minimum=1, maximum=65535)
        database_name = _require_str(source, "DATABASE_NAME")
        database_user = _require_str(source, "DATABASE_USER")
        database_password = _require_str(source, "DATABASE_PASSWORD")

        encryption_key = _require_str(source, "ENCRYPTION_KEY")
        try:
            raw_key = base64.urlsafe_b64decode(encryption_key.encode("ascii"))
        except Exception as exc:
            raise ConfigurationError("ENCRYPTION_KEY must be valid URL-safe base64.") from exc
        if len(raw_key) != 32:
            raise ConfigurationError("ENCRYPTION_KEY must decode to exactly 32 bytes for AES-256-GCM.")

        session_auth_base_url = _require_str(source, "SESSION_AUTH_BASE_URL")
        parsed_url = urlparse(session_auth_base_url)
        if parsed_url.scheme != "https" and app_env == "production":
            raise ConfigurationError("SESSION_AUTH_BASE_URL must use HTTPS in production.")
        if not parsed_url.netloc:
            raise ConfigurationError("SESSION_AUTH_BASE_URL must include a valid host.")

        session_auth_secret = _require_str(source, "SESSION_AUTH_SECRET")
        if len(session_auth_secret) < 16:
            raise ConfigurationError("SESSION_AUTH_SECRET must be at least 16 characters.")

        return cls(
            app_env=app_env,
            app_debug=app_debug,
            app_version=app_version,
            bot_username=raw_bot_username,
            bot_token=bot_token,
            admin_id=admin_id,
            telegram_api_id=telegram_api_id,
            telegram_api_hash=telegram_api_hash,
            database_host=database_host,
            database_port=database_port,
            database_name=database_name,
            database_user=database_user,
            database_password=database_password,
            encryption_key=encryption_key,
            max_file_size_mb=_parse_int(source, "MAX_FILE_SIZE_MB", default=10, minimum=1, maximum=50),
            max_records_per_file=_parse_int(source, "MAX_RECORDS_PER_FILE", default=50_000, minimum=1, maximum=250_000),
            max_concurrent_jobs=_parse_int(source, "MAX_CONCURRENT_JOBS", default=3, minimum=1, maximum=20),
            rate_limit_requests_per_minute=_parse_int(source, "RATE_LIMIT_REQUESTS_PER_MINUTE", default=30, minimum=1, maximum=300),
            invitation_batch_limit=_parse_int(source, "INVITATION_BATCH_LIMIT", default=25, minimum=1, maximum=100),
            min_operation_delay_seconds=_parse_int(source, "MIN_OPERATION_DELAY_SECONDS", default=3, minimum=1, maximum=60),
            log_level=source.get("LOG_LEVEL", "INFO").strip().upper() or "INFO",
            session_auth_base_url=session_auth_base_url.rstrip("/"),
            session_auth_secret=session_auth_secret,
            session_auth_ttl_seconds=_parse_int(source, "SESSION_AUTH_TTL_SECONDS", default=300, minimum=60, maximum=900),
        )

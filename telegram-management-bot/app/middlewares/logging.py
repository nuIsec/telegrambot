"""Structured logging configuration and middleware with secret redaction."""

from __future__ import annotations

import logging
from typing import Any, Awaitable, Callable, Iterable

from app.utils.redaction import RedactingFilter


def configure_structured_logging(level: str = "INFO", secrets_to_redact: Iterable[str] = ()) -> logging.Logger:
    """Configure root logger with redacting filter so secrets never hit stdout/files."""
    logger = logging.getLogger("tg_mgmt_bot")
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))
    logger.handlers.clear()

    handler = logging.StreamHandler()
    formatter = logging.Formatter(
        '{"ts":"%(asctime)s","level":"%(levelname)s","logger":"%(name)s","msg":"%(message)s"}'
    )
    handler.setFormatter(formatter)
    handler.addFilter(RedactingFilter(secrets_to_redact))
    logger.addHandler(handler)
    return logger


class StructuredLoggingMiddleware:
    """Logs update metadata without recording message text, auth codes, or file bytes."""

    def __init__(self, logger: logging.Logger) -> None:
        self._logger = logger

    async def __call__(
        self,
        handler: Callable[[Any, dict[str, Any]], Awaitable[Any]],
        event: Any,
        data: dict[str, Any],
    ) -> Any:
        from_user = getattr(event, "from_user", None)
        uid = getattr(from_user, "id", "unknown")
        event_kind = type(event).__name__
        self._logger.info("update_received kind=%s user_id=%s", event_kind, uid)
        return await handler(event, data)

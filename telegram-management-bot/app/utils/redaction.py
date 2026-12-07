"""Sensitive-data redaction utilities for structured logging."""

from __future__ import annotations

import logging
import re
from typing import Iterable

_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    # Telegram bot tokens: <digits>:<35+ chars>
    (re.compile(r"\b\d{6,12}:[A-Za-z0-9_-]{25,}\b"), "[REDACTED_BOT_TOKEN]"),
    # MySQL / generic DB connection URLs with credentials
    (re.compile(r"(mysql\+[a-z]+://[^:]+:)([^@]+)(@)", re.IGNORECASE), r"\1[REDACTED]\3"),
    # 32-hex API hashes or session strings
    (re.compile(r"\b[a-f0-9]{32}\b", re.IGNORECASE), "[REDACTED_HEX_SECRET]"),
    # Auth / OTP / 2FA fields in key=value or JSON strings
    (
        re.compile(
            r"(?i)(token|password|passcode|otp|code|2fa|api_hash|session_string|encryption_key|secret)"
            r"(\s*[:=]\s*['\"]?)([^'\"\s,}]+)"
        ),
        r"\1\2[REDACTED]",
    ),
    # Bearer tokens
    (re.compile(r"(?i)(Bearer\s+)[A-Za-z0-9._~+/=-]+"), r"\1[REDACTED]"),
)


def redact_text(text: str, extra_secrets: Iterable[str] = ()) -> str:
    """Redact known credential patterns and explicit secret strings from log text."""
    if not text:
        return text
    sanitized = text
    for secret in extra_secrets:
        if secret and len(secret) >= 6:
            sanitized = sanitized.replace(secret, "[REDACTED]")
    for pattern, replacement in _PATTERNS:
        sanitized = pattern.sub(replacement, sanitized)
    return sanitized


class RedactingFilter(logging.Filter):
    """Logging filter that scrubs credentials and sensitive tokens from log records."""

    def __init__(self, extra_secrets: Iterable[str] = ()) -> None:
        super().__init__()
        self._secrets = tuple(s for s in extra_secrets if s and len(s) >= 6)

    def filter(self, record: logging.LogRecord) -> bool:
        if isinstance(record.msg, str):
            record.msg = redact_text(record.msg, self._secrets)
        if record.args:
            if isinstance(record.args, dict):
                record.args = {
                    k: redact_text(str(v), self._secrets) if isinstance(v, str) else v
                    for k, v in record.args.items()
                }
            elif isinstance(record.args, tuple):
                record.args = tuple(
                    redact_text(a, self._secrets) if isinstance(a, str) else a
                    for a in record.args
                )
        return True

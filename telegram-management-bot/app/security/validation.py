"""Strict input validation for IDs, channels, files, and callback tokens."""

from __future__ import annotations

import re
from pathlib import Path

# Telegram user IDs are positive 64-bit integers (practically 5 to 15 digits)
_TELEGRAM_USER_ID_RE = re.compile(r"^[1-9][0-9]{4,14}$")
# Telegram usernames: 5-32 alphanumeric/underscore chars, starting with letter
_USERNAME_RE = re.compile(r"^@?([A-Za-z][A-Za-z0-9_]{3,30}[A-Za-z0-9])$")
# Telegram channel/group links
_TME_LINK_RE = re.compile(
    r"^https?://(?:t\.me|telegram\.me)/(?:(\+[A-Za-z0-9_-]{8,})|([A-Za-z][A-Za-z0-9_]{3,30}[A-Za-z0-9]))/?$"
)
# Numeric channel/supergroup IDs (-100...)
_CHANNEL_ID_RE = re.compile(r"^-100[0-9]{6,15}$")

ALLOWED_FILE_EXTENSIONS = {".csv", ".txt"}
# Binary signatures that must never be accepted even if renamed to .csv/.txt
_DISALLOWED_MAGIC_PREFIXES = (
    b"PK\x03\x04",  # ZIP / XLSX / DOCX
    b"\x7fELF",     # ELF executable
    b"MZ",          # PE executable
    b"%PDF-",       # PDF
    b"\x89PNG",     # PNG
    b"\xff\xd8\xff",  # JPEG
    b"\x1f\x8b",    # GZIP
    b"SQLite format 3",  # SQLite .session file!
)


class ValidationError(ValueError):
    """Raised when user input fails security or format validation."""


def validate_telegram_user_id(raw_value: str | int) -> int | None:
    """Validate and return a positive Telegram user ID, or None if invalid."""
    text = str(raw_value).strip()
    if not _TELEGRAM_USER_ID_RE.match(text):
        return None
    val = int(text)
    if val <= 0 or val > 9_999_999_999_999:
        return None
    return val


def validate_channel_reference(raw_ref: str) -> str:
    """Normalize and validate a public channel username, t.me link, or -100 ID."""
    ref = (raw_ref or "").strip()
    if not ref or len(ref) > 128:
        raise ValidationError("Channel reference must be between 1 and 128 characters.")
    if any(ch in ref for ch in ("\r", "\n", "\x00", " ")):
        raise ValidationError("Channel reference contains illegal whitespace or control characters.")

    if _CHANNEL_ID_RE.match(ref):
        return ref

    link_match = _TME_LINK_RE.match(ref)
    if link_match:
        invite_hash, username = link_match.groups()
        if invite_hash:
            return f"https://t.me/{invite_hash}"
        return f"@{username}"

    user_match = _USERNAME_RE.match(ref)
    if user_match:
        return f"@{user_match.group(1)}"

    raise ValidationError(
        "Invalid channel/group reference. Provide @username, https://t.me/name, or -100... ID."
    )


def validate_uploaded_file_metadata(
    filename: str | None,
    file_size: int | None,
    max_file_size_bytes: int,
) -> str:
    """Validate file name, extension, and size before downloading into RAM."""
    if not filename:
        raise ValidationError("Missing document filename.")
    # Strip path components to prevent path-based confusion even though we never write to disk
    safe_name = Path(filename).name
    ext = Path(safe_name).suffix.lower()
    if ext not in ALLOWED_FILE_EXTENSIONS:
        raise ValidationError("Only .csv and .txt files are supported.")
    if file_size is None or file_size <= 0:
        raise ValidationError("Uploaded file is empty or size could not be verified.")
    if file_size > max_file_size_bytes:
        max_mb = max_file_size_bytes // (1024 * 1024)
        raise ValidationError(f"File exceeds maximum allowed size of {max_mb} MB.")
    return ext


def validate_in_memory_payload(raw_bytes: bytes, max_file_size_bytes: int) -> str:
    """Verify raw bytes in RAM are safe UTF-8 text and not disguised binary content."""
    if not raw_bytes:
        raise ValidationError("Uploaded file contains no data.")
    if len(raw_bytes) > max_file_size_bytes:
        raise ValidationError("In-memory payload exceeds configured size limit.")
    for magic in _DISALLOWED_MAGIC_PREFIXES:
        if raw_bytes.startswith(magic):
            raise ValidationError("Disallowed binary file signature detected.")
    if b"\x00" in raw_bytes[:4096]:
        raise ValidationError("Binary null bytes detected; plain text CSV/TXT expected.")

    try:
        text = raw_bytes.decode("utf-8-sig")
    except UnicodeDecodeError:
        try:
            text = raw_bytes.decode("latin-1")
            # Reject control-heavy binary streams
            control_chars = sum(1 for ch in text[:1024] if ord(ch) < 32 and ch not in "\r\n\t")
            if control_chars > 5:
                raise ValidationError("Unsupported file encoding or binary content.")
        except UnicodeDecodeError as exc:
            raise ValidationError("File must be UTF-8 encoded text.") from exc
    return text


def validate_page_number(page: int, total_pages: int) -> int:
    """Clamp pagination index safely within [0, max(0, total_pages - 1)]."""
    if total_pages <= 0:
        return 0
    return max(0, min(page, total_pages - 1))

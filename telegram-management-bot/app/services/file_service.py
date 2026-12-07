"""Strict In-Memory CSV/TXT Processing Service (ZERO DISK OR DB FILE STORAGE).

All uploaded documents are read directly into io.BytesIO in RAM, parsed,
deduplicated, and converted strictly into validated integer IDs held only in
a bounded per-user ephemeral memory buffer. Raw document bytes and strings are
released immediately in a finally block.
"""

from __future__ import annotations

import csv
import io
import time
from dataclasses import dataclass

from app.security.validation import (
    ValidationError,
    validate_in_memory_payload,
    validate_telegram_user_id,
    validate_uploaded_file_metadata,
)
from app.utils.cleanup import clear_transient_collections


@dataclass(frozen=True)
class FileProcessingSummary:
    """Metadata-only summary safe to display and log (contains NO file contents)."""

    file_extension: str
    byte_size: int
    total_records: int
    valid_unique_ids: int
    duplicate_count: int
    invalid_count: int
    empty_lines: int
    truncated: bool = False


class InMemoryBufferStore:
    """Bounded per-user RAM-only storage for active session ID sets.

    Never writes to disk, never persists to MySQL, and supports explicit purge.
    """

    def __init__(self, ttl_seconds: int = 1800) -> None:
        self._ttl_seconds = ttl_seconds
        self._buffers: dict[int, tuple[float, list[int], str]] = {}

    def put(self, user_id: int, ids: list[int], source_label: str) -> None:
        self._evict_expired()
        # Store a shallow copy of validated integers only
        self._buffers[user_id] = (time.monotonic(), list(ids), source_label)

    def get(self, user_id: int) -> tuple[list[int], str] | None:
        self._evict_expired()
        entry = self._buffers.get(user_id)
        if entry is None:
            return None
        _, ids, label = entry
        return list(ids), label

    def count(self, user_id: int) -> int:
        entry = self.get(user_id)
        return len(entry[0]) if entry else 0

    def purge(self, user_id: int) -> bool:
        entry = self._buffers.pop(user_id, None)
        if entry is None:
            return False
        _, ids, _ = entry
        clear_transient_collections(ids)
        return True

    def _evict_expired(self) -> None:
        now = time.monotonic()
        expired = [uid for uid, (ts, _, _) in self._buffers.items() if now - ts > self._ttl_seconds]
        for uid in expired:
            self.purge(uid)


class InMemoryFileService:
    """Processes uploaded CSV/TXT documents strictly inside RAM."""

    _PREFERRED_ID_HEADERS = {"user_id", "userid", "telegram_id", "id", "uid"}

    def __init__(
        self,
        buffer_store: InMemoryBufferStore,
        max_file_size_bytes: int,
        max_records_per_file: int,
    ) -> None:
        self._buffer_store = buffer_store
        self._max_file_size_bytes = max_file_size_bytes
        self._max_records_per_file = max_records_per_file

    def process_bytes_stream(
        self,
        user_id: int,
        filename: str | None,
        byte_stream: io.BytesIO,
    ) -> FileProcessingSummary:
        """Read, validate, parse, and deduplicate a document from an in-memory BytesIO stream."""
        raw_bytes: bytes = b""
        decoded_text: str = ""
        seen_ids: set[int] = set()
        unique_ids: list[int] = []
        text_io: io.StringIO | None = None

        try:
            raw_bytes = byte_stream.getvalue()
            ext = validate_uploaded_file_metadata(filename, len(raw_bytes), self._max_file_size_bytes)
            decoded_text = validate_in_memory_payload(raw_bytes, self._max_file_size_bytes)

            total_records = 0
            duplicate_count = 0
            invalid_count = 0
            empty_lines = 0
            truncated = False

            text_io = io.StringIO(decoded_text)
            if ext == ".txt":
                for raw_line in text_io:
                    stripped = raw_line.strip()
                    if not stripped:
                        empty_lines += 1
                        continue
                    tokens = [tok for tok in stripped.replace(",", " ").split() if tok]
                    for tok in tokens:
                        if total_records >= self._max_records_per_file:
                            truncated = True
                            break
                        total_records += 1
                        uid = validate_telegram_user_id(tok)
                        if uid is None:
                            invalid_count += 1
                        elif uid in seen_ids:
                            duplicate_count += 1
                        else:
                            seen_ids.add(uid)
                            unique_ids.append(uid)
                    if truncated:
                        break
            else:
                reader = csv.reader(text_io)
                id_col_idx: int | None = None
                for row_idx, row in enumerate(reader):
                    if not row or all(not cell.strip() for cell in row):
                        empty_lines += 1
                        continue
                    if row_idx == 0:
                        lowered = [c.strip().lower() for c in row]
                        matched = [i for i, h in enumerate(lowered) if h in self._PREFERRED_ID_HEADERS]
                        if matched:
                            id_col_idx = matched[0]
                            continue  # header row consumed
                    if total_records >= self._max_records_per_file:
                        truncated = True
                        break

                    total_records += 1
                    candidate = self._pick_csv_id_cell(row, id_col_idx)
                    uid = validate_telegram_user_id(candidate) if candidate is not None else None
                    if uid is None:
                        invalid_count += 1
                    elif uid in seen_ids:
                        duplicate_count += 1
                    else:
                        seen_ids.add(uid)
                        unique_ids.append(uid)

            if total_records == 0:
                raise ValidationError("No candidate records were found in the uploaded file.")

            self._buffer_store.put(user_id, unique_ids, f"In-memory {ext.upper()} upload")
            return FileProcessingSummary(
                file_extension=ext,
                byte_size=len(raw_bytes),
                total_records=total_records,
                valid_unique_ids=len(unique_ids),
                duplicate_count=duplicate_count,
                invalid_count=invalid_count,
                empty_lines=empty_lines,
                truncated=truncated,
            )
        finally:
            if text_io is not None and not text_io.closed:
                text_io.close()
            raw_bytes = b""
            decoded_text = ""
            clear_transient_collections(byte_stream, seen_ids, unique_ids)

    @staticmethod
    def _pick_csv_id_cell(row: list[str], preferred_idx: int | None) -> str | None:
        if preferred_idx is not None and preferred_idx < len(row):
            return row[preferred_idx].strip()
        for cell in row:
            stripped = cell.strip()
            if stripped.isdigit():
                return stripped
        return row[0].strip() if row else None

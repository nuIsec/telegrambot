"""HTML message formatting and escaping helpers for aiogram Bot API responses."""

from __future__ import annotations

import html
from typing import Iterable


def esc(value: object) -> str:
    """Escape text safely for Telegram HTML parse mode."""
    return html.escape(str(value), quote=True)


def format_kv_lines(pairs: Iterable[tuple[str, object]]) -> str:
    """Format clean label/value lines with HTML escaping."""
    return "\n".join(f"• <b>{esc(k)}:</b> <code>{esc(v)}</code>" for k, v in pairs)

"""Common keyboard primitives, pagination, confirmation dialogs, and aiogram builder."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.utils.callbacks import build_callback_data

try:
    from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
    AIOGRAM_AVAILABLE = True
except ImportError:  # pragma: no cover
    AIOGRAM_AVAILABLE = False


@dataclass(frozen=True)
class ButtonItem:
    """Framework-agnostic inline button representation bound to CALLBACK_REGISTRY."""

    text: str
    callback_data: str | None = None
    url: str | None = None


def to_markup(rows: list[list[ButtonItem]]) -> Any:
    """Convert ButtonItem rows to aiogram InlineKeyboardMarkup when available, else dict."""
    if AIOGRAM_AVAILABLE:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text=b.text, callback_data=b.callback_data, url=b.url)
                    for b in row
                ]
                for row in rows
            ]
        )
    return {"inline_keyboard": [[{"text": b.text, "callback_data": b.callback_data, "url": b.url} for b in row] for row in rows]}


def nav_footer_row(back_callback: str = "nav:main", include_refresh: bool = True) -> list[ButtonItem]:
    """Consistent navigation footer: Back, Refresh, Main Menu, Cancel/Close."""
    row = [ButtonItem("⬅️ Back", callback_data=build_callback_data(back_callback))]
    if include_refresh:
        row.append(ButtonItem("🔄 Refresh", callback_data=build_callback_data("nav:refresh")))
    row.append(ButtonItem("🏠 Main Menu", callback_data=build_callback_data("nav:main")))
    row.append(ButtonItem("✖️ Close", callback_data=build_callback_data("nav:close")))
    return row


def pagination_row(page_callback_prefix: str, page: int, total_pages: int) -> list[ButtonItem]:
    """Consistent pagination controls using Previous Page / Indicator / Next Page."""
    if total_pages <= 1:
        return []
    row: list[ButtonItem] = []
    if page > 0:
        row.append(ButtonItem("◀️ Previous Page", callback_data=build_callback_data(page_callback_prefix, page - 1)))
    row.append(ButtonItem(f"📄 {page + 1}/{total_pages}", callback_data=build_callback_data("nav:noop")))
    if page + 1 < total_pages:
        row.append(ButtonItem("Next Page ▶️", callback_data=build_callback_data(page_callback_prefix, page + 1)))
    return row


def confirmation_keyboard(confirm_callback: str, cancel_callback: str = "nav:cancel") -> Any:
    """Standard two-step confirmation dialog."""
    return to_markup([
        [
            ButtonItem("✅ Confirm", callback_data=confirm_callback),
            ButtonItem("✖️ Cancel", callback_data=cancel_callback),
        ],
        [ButtonItem("🏠 Main Menu", callback_data=build_callback_data("nav:main"))],
    ])

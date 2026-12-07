"""Channel management keyboard builder."""

from __future__ import annotations

from typing import Any

from app.database.models import ChannelDTO
from app.keyboards.common import ButtonItem, nav_footer_row, pagination_row, to_markup
from app.utils.callbacks import build_callback_data


def build_channels_keyboard(channels: list[ChannelDTO], page: int = 0, page_size: int = 4) -> Any:
    total_pages = max(1, (len(channels) + page_size - 1) // page_size) if channels else 0
    slice_items = channels[page * page_size : (page + 1) * page_size]

    rows: list[list[ButtonItem]] = [
        [
            ButtonItem("➕ Add / Verify Channel", callback_data=build_callback_data("chan:add")),
            ButtonItem("🛡 Re-Verify Rights", callback_data=build_callback_data("chan:verify")),
        ],
    ]
    for ch in slice_items:
        prefix = "✅ " if ch.is_selected else "📢 "
        rows.append([
            ButtonItem(f"{prefix}{ch.title[:22]}", callback_data=build_callback_data("chan:select", ch.id)),
            ButtonItem("🗑 Remove", callback_data=build_callback_data("chan:remove", ch.id)),
        ])
    pager = pagination_row("chan:page", page, total_pages)
    if pager:
        rows.append(pager)
    rows.append(nav_footer_row())
    return to_markup(rows)

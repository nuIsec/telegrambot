"""ID extraction keyboard builder."""

from __future__ import annotations

from typing import Any

from app.keyboards.common import ButtonItem, nav_footer_row, pagination_row, to_markup
from app.utils.callbacks import build_callback_data


def build_extraction_keyboard(has_buffer: bool = False, page: int = 0, total_pages: int = 0) -> Any:
    rows: list[list[ButtonItem]] = [
        [ButtonItem("🔍 Start Extraction", callback_data=build_callback_data("ext:start"))],
        [
            ButtonItem("👥 Public / Eligible", callback_data=build_callback_data("ext:mode_public")),
            ButtonItem("⚡ Recently Active", callback_data=build_callback_data("ext:mode_active")),
        ],
    ]
    if has_buffer:
        rows.append([
            ButtonItem("✉️ Prepare Invitations", callback_data=build_callback_data("inv:prepare")),
            ButtonItem("🧹 Clear Memory Buffer", callback_data=build_callback_data("ext:clear_ram")),
        ])
    pager = pagination_row("ext:page", page, total_pages)
    if pager:
        rows.append(pager)
    rows.append(nav_footer_row())
    return to_markup(rows)

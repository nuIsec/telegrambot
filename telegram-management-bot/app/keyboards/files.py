"""In-memory file processing keyboard builder."""

from __future__ import annotations

from typing import Any

from app.keyboards.common import ButtonItem, nav_footer_row, to_markup
from app.utils.callbacks import build_callback_data


def build_files_keyboard(has_buffer: bool = False) -> Any:
    rows: list[list[ButtonItem]] = [
        [ButtonItem("📤 Upload CSV / TXT (RAM Only)", callback_data=build_callback_data("file:upload_prompt"))],
        [
            ButtonItem("📊 Memory Summary", callback_data=build_callback_data("file:summary")),
            ButtonItem("🧹 Purge RAM Buffer", callback_data=build_callback_data("file:clear_ram")),
        ],
    ]
    if has_buffer:
        rows.append([ButtonItem("✉️ Prepare Consent Batch", callback_data=build_callback_data("inv:prepare"))])
    rows.append(nav_footer_row())
    return to_markup(rows)

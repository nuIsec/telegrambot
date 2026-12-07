"""User workspace settings keyboard builder."""

from __future__ import annotations

from typing import Any

from app.database.models import UserSettingsDTO
from app.keyboards.common import ButtonItem, nav_footer_row, to_markup
from app.utils.callbacks import build_callback_data


def build_settings_keyboard(settings: UserSettingsDTO) -> Any:
    notify_label = "ON" if settings.notify_on_completion else "OFF"
    dedup_label = "ON" if settings.strict_deduplication else "OFF"
    rows: list[list[ButtonItem]] = [
        [
            ButtonItem(f"⏱ Delay: {settings.operation_delay_seconds}s", callback_data=build_callback_data("set:delay")),
            ButtonItem(f"📦 Batch Cap: {settings.batch_limit}", callback_data=build_callback_data("set:batch")),
        ],
        [
            ButtonItem(f"🔔 Alerts: {notify_label}", callback_data=build_callback_data("set:notify")),
            ButtonItem(f"🧹 Dedup: {dedup_label}", callback_data=build_callback_data("set:dedup")),
        ],
        nav_footer_row(),
    ]
    return to_markup(rows)

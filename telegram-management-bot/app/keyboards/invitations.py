"""Consent-based invitation workflow keyboard builder."""

from __future__ import annotations

from typing import Any

from app.keyboards.common import ButtonItem, nav_footer_row, to_markup
from app.utils.callbacks import build_callback_data


def build_invitations_keyboard(can_confirm: bool = False) -> Any:
    rows: list[list[ButtonItem]] = [
        [ButtonItem("📋 Preview Destination & Batch", callback_data=build_callback_data("inv:prepare"))],
        [ButtonItem("🔗 Generate Opt-In Invite Link", callback_data=build_callback_data("inv:generate_link"))],
    ]
    if can_confirm:
        rows.append([
            ButtonItem("✅ Confirm Consent & Start", callback_data=build_callback_data("inv:confirm_consent")),
            ButtonItem("✖️ Cancel", callback_data=build_callback_data("inv:cancel_flow")),
        ])
    rows.append(nav_footer_row())
    return to_markup(rows)

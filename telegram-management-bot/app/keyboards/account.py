"""Account management keyboard builder."""

from __future__ import annotations

from typing import Any

from app.keyboards.common import ButtonItem, nav_footer_row, to_markup
from app.utils.callbacks import build_callback_data


def build_account_keyboard(is_connected: bool, portal_url: str | None = None) -> Any:
    rows: list[list[ButtonItem]] = [
        [
            ButtonItem("📡 Connection Status", callback_data=build_callback_data("acc:status")),
            ButtonItem("⚠️ Auth Errors", callback_data=build_callback_data("acc:errors")),
        ],
    ]
    if portal_url:
        rows.append([ButtonItem("🔐 Open Secure Login Portal", url=portal_url)])
    if is_connected:
        rows.append([
            ButtonItem("🔁 Reconnect", callback_data=build_callback_data("acc:reconnect")),
            ButtonItem("🔌 Disconnect", callback_data=build_callback_data("acc:disconnect")),
        ])
    else:
        rows.append([ButtonItem("🔗 Link Telegram Account", callback_data=build_callback_data("acc:link"))])

    rows.append(nav_footer_row())
    return to_markup(rows)

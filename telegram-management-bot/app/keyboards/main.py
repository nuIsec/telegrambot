"""Main menu inline keyboard builder."""

from __future__ import annotations

from typing import Any

from app.keyboards.common import ButtonItem, to_markup
from app.utils.callbacks import build_callback_data


def build_main_menu_keyboard(is_admin: bool = False) -> Any:
    """Build native Telegram inline keyboard for the main bot interface."""
    rows: list[list[ButtonItem]] = [
        [
            ButtonItem("👤 Account Management", callback_data=build_callback_data("menu:account")),
            ButtonItem("🔍 Extract IDs", callback_data=build_callback_data("menu:extract")),
        ],
        [
            ButtonItem("📄 Process Files", callback_data=build_callback_data("menu:files")),
            ButtonItem("📢 Channel Management", callback_data=build_callback_data("menu:channels")),
        ],
        [
            ButtonItem("✉️ Invitation Management", callback_data=build_callback_data("menu:invite")),
            ButtonItem("⚙️ Jobs & Tasks", callback_data=build_callback_data("menu:jobs")),
        ],
        [
            ButtonItem("📊 Statistics", callback_data=build_callback_data("menu:stats")),
            ButtonItem("🛠 Settings", callback_data=build_callback_data("menu:settings")),
        ],
        [
            ButtonItem("📘 Help & Documentation", callback_data=build_callback_data("menu:help")),
        ],
    ]
    if is_admin:
        rows.append([ButtonItem("🛡 Admin Panel", callback_data=build_callback_data("menu:admin"))])
    return to_markup(rows)

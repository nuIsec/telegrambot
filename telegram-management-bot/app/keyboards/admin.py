"""Admin dashboard keyboard builder (shown only to ADMIN_ID, independently verified)."""

from __future__ import annotations

from typing import Any

from app.database.models import UserDTO
from app.keyboards.common import ButtonItem, nav_footer_row, pagination_row, to_markup
from app.utils.callbacks import build_callback_data


def build_admin_keyboard(
    maintenance_mode: bool = False,
    users: list[UserDTO] | None = None,
    page: int = 0,
    total_users: int = 0,
    page_size: int = 6,
) -> Any:
    maint_text = "🟢 Maintenance: OFF" if not maintenance_mode else "🟠 Maintenance: ON"
    rows: list[list[ButtonItem]] = [
        [
            ButtonItem("📊 Overview", callback_data=build_callback_data("adm:overview")),
            ButtonItem("👥 Users", callback_data=build_callback_data("adm:users")),
        ],
        [
            ButtonItem("⚙️ Job Monitor", callback_data=build_callback_data("adm:jobs")),
            ButtonItem("🩺 Health & Errors", callback_data=build_callback_data("adm:health")),
        ],
        [
            ButtonItem(maint_text, callback_data=build_callback_data("adm:maintenance")),
            ButtonItem("📜 Audit Logs", callback_data=build_callback_data("adm:audit")),
        ],
        [
            ButtonItem("⚙️ App Settings", callback_data=build_callback_data("adm:settings")),
        ],
    ]
    if users:
        for u in users:
            status_tag = "🔴 Unban" if u.is_blocked else "🛡 Block"
            rows.append([
                ButtonItem(
                    f"{status_tag} {u.telegram_user_id}",
                    callback_data=build_callback_data("adm:user_toggle_ban", u.telegram_user_id),
                )
            ])
        total_pages = max(1, (total_users + page_size - 1) // page_size)
        pager = pagination_row("adm:page", page, total_pages)
        if pager:
            rows.append(pager)
    rows.append(nav_footer_row())
    return to_markup(rows)

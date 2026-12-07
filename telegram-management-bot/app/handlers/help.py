"""Help & documentation handler (/help and menu:help)."""

from __future__ import annotations

from typing import Any

from app.handlers.context import AppServices, respond_message
from app.keyboards.common import nav_footer_row, to_markup
from app.security.permissions import ActorContext

HELP_TEXT = (
    "<b>Bot Command &amp; Safety Guide</b>\n\n"
    "• <code>/start</code> — Open the main interactive dashboard\n"
    "• <code>/account</code> — Link or manage encrypted MTProto sessions\n"
    "• <code>/extract</code> — Extract authorized group participant IDs (RAM only)\n"
    "• <code>/files</code> — Process CSV/TXT files in memory (never saved to disk)\n"
    "• <code>/channels</code> — Select &amp; verify destination channel admin rights\n"
    "• <code>/jobs</code> — Monitor or cancel asynchronous jobs\n"
    "• <code>/settings</code> — Adjust safe rate-limit delays &amp; batch caps\n"
    "• <code>/status</code> — Quick status of account, channel, and RAM buffer\n"
    "• <code>/cancel</code> — Abort active wizard and purge memory buffer\n"
    "• <code>/admin</code> — System dashboard (restricted to ADMIN_ID)\n\n"
    "<b>Privacy &amp; Compliance:</b>\n"
    "Uploaded files are parsed strictly in RAM and released immediately. "
    "Invitations require verified channel admin rights and explicit recipient consent."
)


async def cmd_help(message: Any, actor: ActorContext, services: AppServices) -> None:
    await respond_message(
        message,
        HELP_TEXT,
        reply_markup=to_markup([nav_footer_row(include_refresh=False)]),
    )


async def cb_menu(callback: Any, actor: ActorContext, services: AppServices) -> None:
    await respond_message(
        callback,
        HELP_TEXT,
        reply_markup=to_markup([nav_footer_row(include_refresh=False)]),
        edit=True,
    )
    await callback.answer()

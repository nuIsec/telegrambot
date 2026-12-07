"""Core navigation, /start, /status, /cancel, statistics, and common callbacks."""

from __future__ import annotations

from typing import Any

from app.handlers.context import AppServices, respond_message
from app.keyboards.main import build_main_menu_keyboard
from app.security.permissions import ActorContext
from app.utils.formatting import esc, format_kv_lines


def main_menu_text(actor: ActorContext) -> str:
    role_label = "Administrator" if actor.is_admin else "Standard Workspace"
    return (
        "<b>Telegram Account &amp; Channel Management Console</b>\n\n"
        f"Workspace: <code>{esc(actor.telegram_user_id)}</code> · {esc(role_label)}\n"
        "All CSV/TXT uploads are processed strictly in RAM with zero server disk storage.\n"
        "Select an operation below:"
    )


async def cmd_start(message: Any, actor: ActorContext, services: AppServices) -> None:
    services.states.clear(actor.telegram_user_id)
    await respond_message(
        message,
        main_menu_text(actor),
        reply_markup=build_main_menu_keyboard(is_admin=actor.is_admin),
    )


async def cmd_cancel(message: Any, actor: ActorContext, services: AppServices) -> None:
    services.states.clear(actor.telegram_user_id)
    purged = services.buffer_store.purge(actor.telegram_user_id)
    suffix = " Ephemeral RAM buffer purged." if purged else ""
    await respond_message(
        message,
        f"✖️ Active workflow cancelled.{suffix}",
        reply_markup=build_main_menu_keyboard(is_admin=actor.is_admin),
    )


async def cmd_status(message: Any, actor: ActorContext, services: AppServices) -> None:
    account = await services.account_service.get_status(actor.telegram_user_id)
    selected = await services.channel_service.get_selected_channel(actor)
    active_jobs = await services.repo.count_active_jobs(actor.telegram_user_id)
    ram_count = services.buffer_store.count(actor.telegram_user_id)

    body = format_kv_lines([
        ("MTProto Account", account.connection_status),
        ("Destination Channel", selected.channel_ref if selected else "None selected"),
        ("RAM ID Buffer", f"{ram_count} validated IDs"),
        ("Active Jobs", active_jobs),
    ])
    await respond_message(
        message,
        f"<b>Workspace Status</b>\n\n{body}",
        reply_markup=build_main_menu_keyboard(is_admin=actor.is_admin),
    )


async def cb_main_menu(callback: Any, actor: ActorContext, services: AppServices) -> None:
    services.states.clear(actor.telegram_user_id)
    await respond_message(
        callback,
        main_menu_text(actor),
        reply_markup=build_main_menu_keyboard(is_admin=actor.is_admin),
        edit=True,
    )
    await callback.answer()


async def cb_back(callback: Any, actor: ActorContext, services: AppServices) -> None:
    await cb_main_menu(callback, actor, services)


async def cb_cancel(callback: Any, actor: ActorContext, services: AppServices) -> None:
    services.states.clear(actor.telegram_user_id)
    services.buffer_store.purge(actor.telegram_user_id)
    await respond_message(
        callback,
        "✖️ Operation cancelled and temporary memory cleared.",
        reply_markup=build_main_menu_keyboard(is_admin=actor.is_admin),
        edit=True,
    )
    await callback.answer("Cancelled")


async def cb_refresh(callback: Any, actor: ActorContext, services: AppServices) -> None:
    await cmd_status(callback, actor, services)
    await callback.answer("Refreshed")


async def cb_close(callback: Any, actor: ActorContext, services: AppServices) -> None:
    msg = getattr(callback, "message", None)
    if msg is not None and hasattr(msg, "delete"):
        try:
            await msg.delete()
        except Exception:
            await respond_message(callback, "Panel closed.", reply_markup=None, edit=True)
    await callback.answer("Closed")


async def cb_noop(callback: Any, actor: ActorContext, services: AppServices) -> None:
    await callback.answer()


async def cb_stats(callback: Any, actor: ActorContext, services: AppServices) -> None:
    jobs = await services.job_service.list_user_jobs(actor)
    completed = sum(1 for j in jobs if j.status.value in {"completed", "partially_completed"})
    failed = sum(1 for j in jobs if j.status.value == "failed")
    total_invited = sum(j.summary.invitations_sent for j in jobs)
    body = format_kv_lines([
        ("Total Jobs", len(jobs)),
        ("Completed", completed),
        ("Failed", failed),
        ("Consent Invitations Sent", total_invited),
        ("Active RAM IDs", services.buffer_store.count(actor.telegram_user_id)),
    ])
    await respond_message(
        callback,
        f"<b>Personal Statistics</b>\n\n{body}",
        reply_markup=build_main_menu_keyboard(is_admin=actor.is_admin),
        edit=True,
    )
    await callback.answer()

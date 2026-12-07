"""Account management handlers (/account and acc:* callbacks)."""

from __future__ import annotations

from typing import Any

from app.handlers.context import AppServices, respond_message
from app.keyboards.account import build_account_keyboard
from app.keyboards.common import confirmation_keyboard
from app.security.permissions import ActorContext
from app.utils.callbacks import build_callback_data
from app.utils.formatting import format_kv_lines


def _render_account_text(status_dto: Any, extra_note: str = "") -> str:
    body = format_kv_lines([
        ("Connection Status", status_dto.connection_status),
        ("Account Label", status_dto.display_label or "Not linked"),
        ("Masked Phone", status_dto.masked_phone or "—"),
        ("Session Storage", "AES-256-GCM Encrypted" if status_dto.encrypted_session else "None"),
    ])
    note = f"\n\n{extra_note}" if extra_note else ""
    return (
        "<b>Account Management</b>\n\n"
        f"{body}\n\n"
        "<i>Security: Login codes and 2FA passwords are never requested in bot chat.</i>"
        f"{note}"
    )


async def cmd_account(message: Any, actor: ActorContext, services: AppServices) -> None:
    status = await services.account_service.get_status(actor.telegram_user_id)
    is_conn = status.connection_status == "connected"
    await respond_message(
        message,
        _render_account_text(status),
        reply_markup=build_account_keyboard(is_connected=is_conn),
    )


async def cb_menu(callback: Any, actor: ActorContext, services: AppServices) -> None:
    status = await services.account_service.get_status(actor.telegram_user_id)
    await respond_message(
        callback,
        _render_account_text(status),
        reply_markup=build_account_keyboard(is_connected=status.connection_status == "connected"),
        edit=True,
    )
    await callback.answer()


async def cb_status(callback: Any, actor: ActorContext, services: AppServices) -> None:
    await cb_menu(callback, actor, services)


async def cb_link_start(callback: Any, actor: ActorContext, services: AppServices) -> None:
    challenge = services.account_service.create_auth_portal_link(actor.telegram_user_id)
    status = await services.account_service.get_status(actor.telegram_user_id)
    note = (
        f"🔐 Short-lived HTTPS sign-in link generated (valid for {challenge.expires_in_seconds}s).\n"
        "Complete MTProto authentication in the secure browser portal below."
    )
    await respond_message(
        callback,
        _render_account_text(status, extra_note=note),
        reply_markup=build_account_keyboard(
            is_connected=status.connection_status == "connected",
            portal_url=challenge.portal_url,
        ),
        edit=True,
    )
    await callback.answer("Secure auth link ready")


async def cb_reconnect(callback: Any, actor: ActorContext, services: AppServices) -> None:
    try:
        updated = await services.account_service.verify_and_reconnect(actor.telegram_user_id)
        await respond_message(
            callback,
            _render_account_text(updated, extra_note="✅ MTProto connection verified."),
            reply_markup=build_account_keyboard(is_connected=True),
            edit=True,
        )
        await callback.answer("Reconnected")
    except Exception as exc:
        status = await services.account_service.get_status(actor.telegram_user_id)
        await respond_message(
            callback,
            _render_account_text(status, extra_note=f"⚠️ Reconnect failed: {exc}"),
            reply_markup=build_account_keyboard(is_connected=False),
            edit=True,
        )
        await callback.answer("Reconnect failed", show_alert=True)


async def cb_disconnect_confirm(callback: Any, actor: ActorContext, services: AppServices) -> None:
    await respond_message(
        callback,
        "<b>Confirm Account Disconnection</b>\n\n"
        "This will permanently wipe your encrypted MTProto session from the workspace.",
        reply_markup=confirmation_keyboard(build_callback_data("acc:disconnect_yes")),
        edit=True,
    )
    await callback.answer()


async def cb_disconnect_execute(callback: Any, actor: ActorContext, services: AppServices) -> None:
    await services.account_service.disconnect(actor.telegram_user_id)
    status = await services.account_service.get_status(actor.telegram_user_id)
    await respond_message(
        callback,
        _render_account_text(status, extra_note="🔌 Account disconnected and encrypted session wiped."),
        reply_markup=build_account_keyboard(is_connected=False),
        edit=True,
    )
    await callback.answer("Disconnected")


async def cb_errors(callback: Any, actor: ActorContext, services: AppServices) -> None:
    status = await services.account_service.get_status(actor.telegram_user_id)
    err = status.last_error or "No authentication errors recorded."
    await respond_message(
        callback,
        _render_account_text(status, extra_note=f"<b>Last Error:</b> {err}"),
        reply_markup=build_account_keyboard(is_connected=status.connection_status == "connected"),
        edit=True,
    )
    await callback.answer()

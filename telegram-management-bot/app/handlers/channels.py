"""Channel management handlers (/channels and chan:* callbacks)."""

from __future__ import annotations

from typing import Any

from app.handlers.context import AppServices, respond_message
from app.keyboards.channels import build_channels_keyboard
from app.keyboards.common import confirmation_keyboard
from app.security.permissions import ActorContext
from app.utils.callbacks import build_callback_data
from app.utils.formatting import esc, format_kv_lines


def _render_channels_text(channels: list[Any], note: str = "") -> str:
    selected = next((c for c in channels if c.is_selected), None)
    if selected:
        sel_block = format_kv_lines([
            ("Active Destination", selected.title),
            ("Reference", selected.channel_ref),
            ("Admin Verified", "Yes" if selected.is_admin else "No"),
            ("Invite Permission", "Yes" if selected.can_invite_users else "No"),
        ])
    else:
        sel_block = "No destination channel selected yet."
    extra = f"\n\n{note}" if note else ""
    return f"<b>Channel Management</b>\n\n{sel_block}{extra}"


async def cmd_channels(message: Any, actor: ActorContext, services: AppServices) -> None:
    channels = await services.channel_service.list_user_channels(actor)
    await respond_message(
        message,
        _render_channels_text(channels),
        reply_markup=build_channels_keyboard(channels),
    )


async def cb_menu(callback: Any, actor: ActorContext, services: AppServices) -> None:
    channels = await services.channel_service.list_user_channels(actor)
    await respond_message(
        callback,
        _render_channels_text(channels),
        reply_markup=build_channels_keyboard(channels),
        edit=True,
    )
    await callback.answer()


async def cb_list(callback: Any, actor: ActorContext, services: AppServices) -> None:
    await cb_menu(callback, actor, services)


async def cb_add_prompt(callback: Any, actor: ActorContext, services: AppServices) -> None:
    services.states.set(actor.telegram_user_id, "awaiting_channel_ref")
    channels = await services.channel_service.list_user_channels(actor)
    await respond_message(
        callback,
        _render_channels_text(
            channels,
            note="Send the destination channel <code>@username</code>, <code>https://t.me/...</code> link, or <code>-100...</code> ID (or /cancel).",
        ),
        reply_markup=build_channels_keyboard(channels),
        edit=True,
    )
    await callback.answer("Waiting for channel reference")


async def handle_channel_input(message: Any, actor: ActorContext, services: AppServices, raw_ref: str) -> None:
    services.states.clear(actor.telegram_user_id)
    try:
        saved = await services.channel_service.register_and_verify_channel(actor, raw_ref)
        channels = await services.channel_service.list_user_channels(actor)
        note = (
            f"✅ Channel verified: <b>{esc(saved.title)}</b> "
            f"(admin={'Yes' if saved.is_admin else 'No'}, invite={'Yes' if saved.can_invite_users else 'No'})."
        )
        await respond_message(
            message,
            _render_channels_text(channels, note=note),
            reply_markup=build_channels_keyboard(channels),
        )
    except Exception as exc:
        channels = await services.channel_service.list_user_channels(actor)
        await respond_message(
            message,
            _render_channels_text(channels, note=f"⚠️ Could not verify channel: {esc(exc)}"),
            reply_markup=build_channels_keyboard(channels),
        )


async def cb_verify(callback: Any, actor: ActorContext, services: AppServices) -> None:
    try:
        updated = await services.channel_service.verify_selected_channel(actor)
        channels = await services.channel_service.list_user_channels(actor)
        note = f"🛡 Re-verified: admin={updated.is_admin}, can_invite={updated.can_invite_users}."
        await respond_message(
            callback,
            _render_channels_text(channels, note=note),
            reply_markup=build_channels_keyboard(channels),
            edit=True,
        )
        await callback.answer("Permissions verified")
    except Exception as exc:
        await callback.answer(str(exc)[:180], show_alert=True)


async def cb_select(callback: Any, actor: ActorContext, services: AppServices, channel_id: int) -> None:
    try:
        selected = await services.channel_service.select_channel(actor, channel_id)
        channels = await services.channel_service.list_user_channels(actor)
        await respond_message(
            callback,
            _render_channels_text(channels, note=f"✅ Active destination set to <b>{esc(selected.title)}</b>."),
            reply_markup=build_channels_keyboard(channels),
            edit=True,
        )
        await callback.answer("Destination updated")
    except Exception as exc:
        await callback.answer(str(exc)[:180], show_alert=True)


async def cb_remove_confirm(callback: Any, actor: ActorContext, services: AppServices, channel_id: int) -> None:
    channels = await services.channel_service.list_user_channels(actor)
    target = next((c for c in channels if c.id == channel_id), None)
    if target is None:
        await callback.answer("Channel not found", show_alert=True)
        return
    await respond_message(
        callback,
        f"<b>Confirm Channel Removal</b>\n\nRemove <b>{esc(target.title)}</b> (<code>{esc(target.channel_ref)}</code>) from your workspace?",
        reply_markup=confirmation_keyboard(build_callback_data("chan:remove_yes", channel_id)),
        edit=True,
    )
    await callback.answer()


async def cb_remove_execute(callback: Any, actor: ActorContext, services: AppServices, channel_id: int) -> None:
    try:
        await services.channel_service.remove_channel(actor, channel_id)
        channels = await services.channel_service.list_user_channels(actor)
        await respond_message(
            callback,
            _render_channels_text(channels, note="🗑 Channel removed."),
            reply_markup=build_channels_keyboard(channels),
            edit=True,
        )
        await callback.answer("Removed")
    except Exception as exc:
        await callback.answer(str(exc)[:180], show_alert=True)


async def cb_paginate(callback: Any, actor: ActorContext, services: AppServices, page: int) -> None:
    channels = await services.channel_service.list_user_channels(actor)
    await respond_message(
        callback,
        _render_channels_text(channels),
        reply_markup=build_channels_keyboard(channels, page=max(0, page)),
        edit=True,
    )
    await callback.answer()

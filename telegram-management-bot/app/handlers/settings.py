"""User settings handlers (/settings and set:* callbacks)."""

from __future__ import annotations

from typing import Any

from app.handlers.context import AppServices, respond_message
from app.keyboards.settings import build_settings_keyboard
from app.security.permissions import ActorContext
from app.utils.formatting import format_kv_lines


def _render_settings_text(settings: Any) -> str:
    info = format_kv_lines([
        ("Operation Delay", f"{settings.operation_delay_seconds}s"),
        ("Per-Job Batch Cap", settings.batch_limit),
        ("Completion Alerts", "Enabled" if settings.notify_on_completion else "Disabled"),
        ("Strict Deduplication", "Enabled" if settings.strict_deduplication else "Disabled"),
    ])
    return f"<b>Workspace Settings</b>\n\n{info}"


async def cmd_settings(message: Any, actor: ActorContext, services: AppServices) -> None:
    settings = await services.user_service.get_settings(actor.telegram_user_id)
    await respond_message(message, _render_settings_text(settings), reply_markup=build_settings_keyboard(settings))


async def cb_menu(callback: Any, actor: ActorContext, services: AppServices) -> None:
    settings = await services.user_service.get_settings(actor.telegram_user_id)
    await respond_message(callback, _render_settings_text(settings), reply_markup=build_settings_keyboard(settings), edit=True)
    await callback.answer()


async def cb_cycle_delay(callback: Any, actor: ActorContext, services: AppServices) -> None:
    settings = await services.user_service.cycle_delay(actor.telegram_user_id)
    await respond_message(callback, _render_settings_text(settings), reply_markup=build_settings_keyboard(settings), edit=True)
    await callback.answer(f"Delay: {settings.operation_delay_seconds}s")


async def cb_cycle_batch(callback: Any, actor: ActorContext, services: AppServices) -> None:
    settings = await services.user_service.cycle_batch_limit(actor.telegram_user_id)
    await respond_message(callback, _render_settings_text(settings), reply_markup=build_settings_keyboard(settings), edit=True)
    await callback.answer(f"Batch limit: {settings.batch_limit}")


async def cb_toggle_notifications(callback: Any, actor: ActorContext, services: AppServices) -> None:
    settings = await services.user_service.toggle_notifications(actor.telegram_user_id)
    await respond_message(callback, _render_settings_text(settings), reply_markup=build_settings_keyboard(settings), edit=True)
    await callback.answer("Alerts updated")


async def cb_toggle_dedup(callback: Any, actor: ActorContext, services: AppServices) -> None:
    settings = await services.user_service.toggle_deduplication(actor.telegram_user_id)
    await respond_message(callback, _render_settings_text(settings), reply_markup=build_settings_keyboard(settings), edit=True)
    await callback.answer("Deduplication updated")

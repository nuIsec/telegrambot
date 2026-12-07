"""Consent-based invitation handlers (menu:invite and inv:* callbacks)."""

from __future__ import annotations

from typing import Any

from app.handlers.context import AppServices, respond_message
from app.keyboards.invitations import build_invitations_keyboard
from app.keyboards.jobs import build_jobs_keyboard
from app.security.permissions import ActorContext
from app.utils.formatting import esc, format_kv_lines


async def cb_menu(callback: Any, actor: ActorContext, services: AppServices) -> None:
    await cb_prepare(callback, actor, services)


async def cb_prepare(callback: Any, actor: ActorContext, services: AppServices) -> None:
    try:
        preview = await services.invitation_service.prepare_preview(actor)
        info = format_kv_lines([
            ("Destination Channel", f"{preview.channel.title} ({preview.channel.channel_ref})"),
            ("Source Buffer", preview.source_label),
            ("Eligible IDs in RAM", preview.eligible_count),
            ("Bounded Batch Size", preview.capped_batch_count),
            ("Pacing Delay", f"{preview.delay_seconds}s per request"),
        ])
        text = (
            "<b>Consent-Based Invitation Confirmation</b>\n\n"
            f"{info}\n\n"
            "<b>Compliance Notice:</b> Only proceed if all recipients have explicitly opted in. "
            "Alternatively, generate an official Telegram opt-in invite link."
        )
        await respond_message(
            callback,
            text,
            reply_markup=build_invitations_keyboard(can_confirm=True),
            edit=True,
        )
        await callback.answer()
    except Exception as exc:
        await respond_message(
            callback,
            f"<b>Invitation Management</b>\n\n⚠️ {esc(exc)}\n\n"
            "You may still generate an opt-in invite link once a channel is selected.",
            reply_markup=build_invitations_keyboard(can_confirm=False),
            edit=True,
        )
        await callback.answer()


async def cb_confirm_execute(callback: Any, actor: ActorContext, services: AppServices) -> None:
    try:
        async def _notify_done(job):
            settings = await services.user_service.get_settings(actor.telegram_user_id)
            if settings.notify_on_completion and hasattr(callback, "message") and callback.message is not None:
                try:
                    await callback.message.answer(
                        f"✅ Job <code>{esc(job.job_uid)}</code> finished with status <b>{esc(job.status.value)}</b>.\n"
                        f"Sent: {job.summary.invitations_sent} · Already member: {job.summary.already_members} · "
                        f"Privacy restricted: {job.summary.privacy_restricted} · Failed: {job.summary.failed_count}",
                        parse_mode="HTML",
                    )
                except Exception:
                    pass

        job = await services.invitation_service.start_consented_invitation_job(
            actor=actor,
            consent_confirmed=True,
            on_complete=_notify_done,
        )
        jobs = await services.job_service.list_user_jobs(actor)
        await respond_message(
            callback,
            f"🚀 Consented invitation job <code>{esc(job.job_uid)}</code> started.\n"
            "Temporary recipient IDs have been removed from the staging RAM buffer.",
            reply_markup=build_jobs_keyboard(jobs),
            edit=True,
        )
        await callback.answer("Job started")
    except Exception as exc:
        await callback.answer(str(exc)[:180], show_alert=True)


async def cb_invite_link(callback: Any, actor: ActorContext, services: AppServices) -> None:
    try:
        link = await services.invitation_service.generate_opt_in_invite_link(actor)
        await respond_message(
            callback,
            f"<b>Opt-In Channel Invite Link</b>\n\n<code>{esc(link)}</code>\n\n"
            "Share this link with consenting users so they can choose to join directly.",
            reply_markup=build_invitations_keyboard(can_confirm=False),
            edit=True,
        )
        await callback.answer("Invite link ready")
    except Exception as exc:
        await callback.answer(str(exc)[:180], show_alert=True)


async def cb_cancel(callback: Any, actor: ActorContext, services: AppServices) -> None:
    services.buffer_store.purge(actor.telegram_user_id)
    await respond_message(
        callback,
        "✖️ Invitation workflow cancelled and RAM buffer cleared.",
        reply_markup=build_invitations_keyboard(can_confirm=False),
        edit=True,
    )
    await callback.answer("Cancelled")

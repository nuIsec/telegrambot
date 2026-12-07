"""Job monitoring and cancellation handlers (/jobs and job:* callbacks)."""

from __future__ import annotations

from typing import Any

from app.handlers.context import AppServices, respond_message
from app.keyboards.common import confirmation_keyboard
from app.keyboards.jobs import build_jobs_keyboard
from app.security.permissions import ActorContext
from app.utils.callbacks import build_callback_data
from app.utils.formatting import esc, format_kv_lines


def _render_jobs_list(jobs: list[Any], title: str = "Jobs & Tasks") -> str:
    if not jobs:
        return f"<b>{esc(title)}</b>\n\nNo jobs recorded in this category yet."
    lines = [
        f"• <code>{esc(j.job_uid)}</code> — {esc(j.job_type.value)} · <b>{esc(j.status.value)}</b> ({j.progress_percent}%)"
        for j in jobs[:8]
    ]
    return f"<b>{esc(title)}</b>\n\n" + "\n".join(lines)


async def cmd_jobs(message: Any, actor: ActorContext, services: AppServices) -> None:
    jobs = await services.job_service.list_user_jobs(actor)
    await respond_message(message, _render_jobs_list(jobs), reply_markup=build_jobs_keyboard(jobs))


async def cb_menu(callback: Any, actor: ActorContext, services: AppServices) -> None:
    jobs = await services.job_service.list_user_jobs(actor)
    await respond_message(callback, _render_jobs_list(jobs), reply_markup=build_jobs_keyboard(jobs), edit=True)
    await callback.answer()


async def cb_filter_active(callback: Any, actor: ActorContext, services: AppServices) -> None:
    jobs = await services.job_service.list_user_jobs(actor, category="active")
    await respond_message(callback, _render_jobs_list(jobs, "Active Jobs"), reply_markup=build_jobs_keyboard(jobs), edit=True)
    await callback.answer()


async def cb_filter_completed(callback: Any, actor: ActorContext, services: AppServices) -> None:
    jobs = await services.job_service.list_user_jobs(actor, category="completed")
    await respond_message(callback, _render_jobs_list(jobs, "Completed Jobs"), reply_markup=build_jobs_keyboard(jobs), edit=True)
    await callback.answer()


async def cb_filter_failed(callback: Any, actor: ActorContext, services: AppServices) -> None:
    jobs = await services.job_service.list_user_jobs(actor, category="failed")
    await respond_message(callback, _render_jobs_list(jobs, "Failed / Cancelled Jobs"), reply_markup=build_jobs_keyboard(jobs), edit=True)
    await callback.answer()


async def cb_detail(callback: Any, actor: ActorContext, services: AppServices, job_uid: str) -> None:
    try:
        job = await services.job_service.get_owned_job(actor, job_uid)
        s = job.summary
        info = format_kv_lines([
            ("Job ID", job.job_uid),
            ("Type", job.job_type.value),
            ("Status", job.status.value),
            ("Target", job.target_label),
            ("Progress", f"{job.progress_percent}%"),
            ("Encountered", s.total_encountered),
            ("Valid", s.valid_count),
            ("Duplicates", s.duplicate_count),
            ("Invitations Sent", s.invitations_sent),
            ("Already Members", s.already_members),
            ("Privacy Restricted", s.privacy_restricted),
            ("Failed", s.failed_count),
        ])
        err = f"\n\n<b>Note:</b> {esc(job.error_summary)}" if job.error_summary else ""
        jobs = await services.job_service.list_user_jobs(actor)
        await respond_message(callback, f"<b>Job Summary</b>\n\n{info}{err}", reply_markup=build_jobs_keyboard(jobs), edit=True)
        await callback.answer()
    except Exception as exc:
        await callback.answer(str(exc)[:180], show_alert=True)


async def cb_cancel_confirm(callback: Any, actor: ActorContext, services: AppServices, job_uid: str) -> None:
    try:
        job = await services.job_service.get_owned_job(actor, job_uid)
        await respond_message(
            callback,
            f"<b>Confirm Job Cancellation</b>\n\nCancel job <code>{esc(job.job_uid)}</code>?",
            reply_markup=confirmation_keyboard(build_callback_data("job:cancel_yes", job_uid)),
            edit=True,
        )
        await callback.answer()
    except Exception as exc:
        await callback.answer(str(exc)[:180], show_alert=True)


async def cb_cancel_execute(callback: Any, actor: ActorContext, services: AppServices, job_uid: str) -> None:
    try:
        await services.job_service.cancel_job(actor, job_uid)
        jobs = await services.job_service.list_user_jobs(actor)
        await respond_message(
            callback,
            _render_jobs_list(jobs, f"Job {job_uid} Cancelled"),
            reply_markup=build_jobs_keyboard(jobs),
            edit=True,
        )
        await callback.answer("Job cancelled")
    except Exception as exc:
        await callback.answer(str(exc)[:180], show_alert=True)


async def cb_paginate(callback: Any, actor: ActorContext, services: AppServices, page: int) -> None:
    jobs = await services.job_service.list_user_jobs(actor)
    await respond_message(callback, _render_jobs_list(jobs), reply_markup=build_jobs_keyboard(jobs, page=max(0, page)), edit=True)
    await callback.answer()

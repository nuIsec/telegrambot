"""ID extraction handlers (/extract and ext:* callbacks)."""

from __future__ import annotations

from typing import Any

from app.database.models import JobType
from app.handlers.context import AppServices, respond_message
from app.keyboards.extraction import build_extraction_keyboard
from app.security.permissions import ActorContext
from app.utils.formatting import esc, format_kv_lines


def _extraction_overview(services: AppServices, actor: ActorContext, active_only: bool = False, note: str = "") -> str:
    ram_count = services.buffer_store.count(actor.telegram_user_id)
    mode = "Recently Active (Authorized)" if active_only else "Public / Eligible Members"
    info = format_kv_lines([
        ("Extraction Mode", mode),
        ("RAM ID Buffer", f"{ram_count} validated IDs"),
        ("Persistence", "Memory-only (never saved to disk/DB)"),
    ])
    extra = f"\n\n{note}" if note else ""
    return (
        "<b>Authorized ID Extraction</b>\n\n"
        f"{info}\n\n"
        "Only participants visible to your connected account are retrieved; "
        "hidden lists and privacy restrictions are strictly respected."
        f"{extra}"
    )


async def cmd_extract(message: Any, actor: ActorContext, services: AppServices) -> None:
    has_buf = services.buffer_store.count(actor.telegram_user_id) > 0
    await respond_message(
        message,
        _extraction_overview(services, actor),
        reply_markup=build_extraction_keyboard(has_buffer=has_buf),
    )


async def cb_menu(callback: Any, actor: ActorContext, services: AppServices) -> None:
    has_buf = services.buffer_store.count(actor.telegram_user_id) > 0
    await respond_message(
        callback,
        _extraction_overview(services, actor),
        reply_markup=build_extraction_keyboard(has_buffer=has_buf),
        edit=True,
    )
    await callback.answer()


async def cb_mode_public(callback: Any, actor: ActorContext, services: AppServices) -> None:
    services.states.set(actor.telegram_user_id, "awaiting_extract_target", active_only=False)
    await respond_message(
        callback,
        _extraction_overview(
            services,
            actor,
            active_only=False,
            note="Send the target public group @username or https://t.me/... link (or /cancel).",
        ),
        reply_markup=build_extraction_keyboard(has_buffer=services.buffer_store.count(actor.telegram_user_id) > 0),
        edit=True,
    )
    await callback.answer("Public extraction mode selected")


async def cb_mode_active(callback: Any, actor: ActorContext, services: AppServices) -> None:
    services.states.set(actor.telegram_user_id, "awaiting_extract_target", active_only=True)
    await respond_message(
        callback,
        _extraction_overview(
            services,
            actor,
            active_only=True,
            note="Send the target group @username or https://t.me/... link (or /cancel).",
        ),
        reply_markup=build_extraction_keyboard(has_buffer=services.buffer_store.count(actor.telegram_user_id) > 0),
        edit=True,
    )
    await callback.answer("Recently active mode selected")


async def cb_prompt_target(callback: Any, actor: ActorContext, services: AppServices) -> None:
    await cb_mode_public(callback, actor, services)


async def handle_target_input(message: Any, actor: ActorContext, services: AppServices, raw_target: str, active_only: bool) -> None:
    services.states.clear(actor.telegram_user_id)
    try:
        async def _worker(job, cancel_event):
            stats = await services.extraction_service.extract_to_memory(actor, raw_target, active_only=active_only)
            job.target_label = stats.target_label
            return services.extraction_service.to_job_summary(stats)

        stats = await services.extraction_service.extract_to_memory(actor, raw_target, active_only=active_only)
        # Record minimal aggregate job metadata (no IDs persisted!)
        await services.repo.create_job(
            __import__("app.database.models", fromlist=["JobDTO"]).JobDTO(
                job_uid=f"ext-{actor.telegram_user_id}-{len(await services.repo.list_jobs(actor.telegram_user_id)) + 1}",
                owner_telegram_id=actor.telegram_user_id,
                job_type=JobType.EXTRACTION,
                status=__import__("app.database.models", fromlist=["JobStatus"]).JobStatus.PARTIALLY_COMPLETED
                if stats.partial_reason
                else __import__("app.database.models", fromlist=["JobStatus"]).JobStatus.COMPLETED,
                target_label=stats.target_label,
                progress_percent=100,
                summary=services.extraction_service.to_job_summary(stats),
            )
        )
        summary_lines = format_kv_lines([
            ("Target", stats.target_label),
            ("Total Encountered", stats.total_encountered),
            ("Valid Unique IDs (RAM)", stats.valid_ids),
            ("Duplicate IDs Filtered", stats.duplicate_ids),
            ("Invalid Records", stats.invalid_records),
            ("Unavailable / Restricted", stats.unavailable_records),
        ])
        partial = f"\n\n⚠️ <b>Notice:</b> {esc(stats.partial_reason)}" if stats.partial_reason else ""
        await respond_message(
            message,
            f"<b>Extraction Summary (Memory Only)</b>\n\n{summary_lines}{partial}",
            reply_markup=build_extraction_keyboard(has_buffer=stats.valid_ids > 0),
        )
    except Exception as exc:
        await respond_message(
            message,
            f"⚠️ Extraction failed: {esc(exc)}",
            reply_markup=build_extraction_keyboard(has_buffer=services.buffer_store.count(actor.telegram_user_id) > 0),
        )


async def cb_clear_ram(callback: Any, actor: ActorContext, services: AppServices) -> None:
    services.buffer_store.purge(actor.telegram_user_id)
    await respond_message(
        callback,
        _extraction_overview(services, actor, note="🧹 Transient extracted IDs purged from RAM."),
        reply_markup=build_extraction_keyboard(has_buffer=False),
        edit=True,
    )
    await callback.answer("Memory buffer cleared")


async def cb_paginate(callback: Any, actor: ActorContext, services: AppServices, page: int = 0) -> None:
    await cb_menu(callback, actor, services)

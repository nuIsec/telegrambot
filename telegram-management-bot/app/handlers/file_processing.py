"""In-memory CSV/TXT document processing handlers (/files and file:* callbacks)."""

from __future__ import annotations

import io
from typing import Any

from app.database.models import JobDTO, JobStatus, JobSummaryDTO, JobType
from app.handlers.context import AppServices, respond_message
from app.keyboards.files import build_files_keyboard
from app.security.permissions import ActorContext
from app.utils.cleanup import clear_transient_collections
from app.utils.formatting import esc, format_kv_lines


def _files_overview(services: AppServices, actor: ActorContext, note: str = "") -> str:
    count = services.buffer_store.count(actor.telegram_user_id)
    max_mb = services.settings.max_file_size_mb
    max_rec = services.settings.max_records_per_file
    info = format_kv_lines([
        ("Allowed Formats", ".csv, .txt (UTF-8)"),
        ("Max File Size", f"{max_mb} MB"),
        ("Max Records", max_rec),
        ("RAM Buffer", f"{count} validated IDs"),
        ("Disk / DB Storage", "NONE (strictly forbidden)"),
    ])
    extra = f"\n\n{note}" if note else ""
    return f"<b>In-Memory File Processor</b>\n\n{info}{extra}"


async def cmd_files(message: Any, actor: ActorContext, services: AppServices) -> None:
    has_buf = services.buffer_store.count(actor.telegram_user_id) > 0
    await respond_message(
        message,
        _files_overview(services, actor),
        reply_markup=build_files_keyboard(has_buffer=has_buf),
    )


async def cb_menu(callback: Any, actor: ActorContext, services: AppServices) -> None:
    has_buf = services.buffer_store.count(actor.telegram_user_id) > 0
    await respond_message(
        callback,
        _files_overview(services, actor),
        reply_markup=build_files_keyboard(has_buffer=has_buf),
        edit=True,
    )
    await callback.answer()


async def cb_prompt_upload(callback: Any, actor: ActorContext, services: AppServices) -> None:
    services.states.set(actor.telegram_user_id, "awaiting_upload_document")
    await respond_message(
        callback,
        _files_overview(
            services,
            actor,
            note="📤 Send your <code>.csv</code> or <code>.txt</code> document now. It will be read directly into RAM without touching disk.",
        ),
        reply_markup=build_files_keyboard(has_buffer=services.buffer_store.count(actor.telegram_user_id) > 0),
        edit=True,
    )
    await callback.answer("Ready for in-memory upload")


async def handle_document_upload(
    message: Any,
    actor: ActorContext,
    services: AppServices,
    filename: str | None,
    byte_stream: io.BytesIO,
) -> None:
    """Process an uploaded document stream strictly in memory and release immediately."""
    services.states.clear(actor.telegram_user_id)
    try:
        summary = services.file_service.process_bytes_stream(
            user_id=actor.telegram_user_id,
            filename=filename,
            byte_stream=byte_stream,
        )
        await services.repo.create_job(
            JobDTO(
                job_uid=f"file-{actor.telegram_user_id}-{len(await services.repo.list_jobs(actor.telegram_user_id)) + 1}",
                owner_telegram_id=actor.telegram_user_id,
                job_type=JobType.FILE_PROCESSING,
                status=JobStatus.COMPLETED,
                target_label=f"In-memory {summary.file_extension}",
                progress_percent=100,
                summary=JobSummaryDTO(
                    total_encountered=summary.total_records,
                    valid_count=summary.valid_unique_ids,
                    duplicate_count=summary.duplicate_count,
                    invalid_count=summary.invalid_count,
                ),
            )
        )
        lines = format_kv_lines([
            ("Format", summary.file_extension),
            ("Bytes Read (RAM)", summary.byte_size),
            ("Records Scanned", summary.total_records),
            ("Valid Unique IDs", summary.valid_unique_ids),
            ("Duplicates Removed", summary.duplicate_count),
            ("Invalid Records", summary.invalid_count),
            ("Empty Lines", summary.empty_lines),
        ])
        trunc = "\n\n⚠️ Record limit reached; remaining rows ignored." if summary.truncated else ""
        await respond_message(
            message,
            f"<b>In-Memory Processing Complete</b>\n\n{lines}{trunc}\n\n"
            "<i>Original document bytes have been released from memory and were never stored on disk.</i>",
            reply_markup=build_files_keyboard(has_buffer=summary.valid_unique_ids > 0),
        )
    except Exception as exc:
        await respond_message(
            message,
            f"⚠️ File rejected: {esc(exc)}",
            reply_markup=build_files_keyboard(has_buffer=services.buffer_store.count(actor.telegram_user_id) > 0),
        )
    finally:
        clear_transient_collections(byte_stream, run_gc=True)


async def cb_summary(callback: Any, actor: ActorContext, services: AppServices) -> None:
    entry = services.buffer_store.get(actor.telegram_user_id)
    if entry is None:
        note = "No active ID buffer in memory."
    else:
        ids, label = entry
        note = f"Active buffer ({esc(label)}): <code>{len(ids)}</code> validated unique IDs."
    await respond_message(
        callback,
        _files_overview(services, actor, note=note),
        reply_markup=build_files_keyboard(has_buffer=entry is not None),
        edit=True,
    )
    await callback.answer()


async def cb_clear_ram(callback: Any, actor: ActorContext, services: AppServices) -> None:
    services.buffer_store.purge(actor.telegram_user_id)
    await respond_message(
        callback,
        _files_overview(services, actor, note="🧹 In-memory ID buffer purged."),
        reply_markup=build_files_keyboard(has_buffer=False),
        edit=True,
    )
    await callback.answer("RAM buffer purged")

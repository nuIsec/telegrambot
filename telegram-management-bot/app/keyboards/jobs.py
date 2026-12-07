"""Jobs & tasks keyboard builder."""

from __future__ import annotations

from typing import Any

from app.database.models import JobDTO, JobStatus
from app.keyboards.common import ButtonItem, nav_footer_row, pagination_row, to_markup
from app.utils.callbacks import build_callback_data


def build_jobs_keyboard(jobs: list[JobDTO], page: int = 0, page_size: int = 4) -> Any:
    total_pages = max(1, (len(jobs) + page_size - 1) // page_size) if jobs else 0
    slice_items = jobs[page * page_size : (page + 1) * page_size]

    rows: list[list[ButtonItem]] = [
        [
            ButtonItem("⏳ Active", callback_data=build_callback_data("job:active")),
            ButtonItem("✅ Completed", callback_data=build_callback_data("job:completed")),
            ButtonItem("⚠️ Failed", callback_data=build_callback_data("job:failed")),
        ],
    ]
    for job in slice_items:
        row = [ButtonItem(f"📌 {job.job_uid} ({job.status.value})", callback_data=build_callback_data("job:detail", job.job_uid))]
        if job.status in {JobStatus.CREATED, JobStatus.WAITING, JobStatus.RUNNING}:
            row.append(ButtonItem("🛑 Cancel", callback_data=build_callback_data("job:cancel", job.job_uid)))
        rows.append(row)

    pager = pagination_row("job:page", page, total_pages)
    if pager:
        rows.append(pager)
    rows.append(nav_footer_row())
    return to_markup(rows)

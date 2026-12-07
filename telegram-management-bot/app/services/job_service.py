"""Bounded asynchronous job queue and lifecycle manager.

Stores ONLY job metadata and aggregate counts (never uploaded files or ID lists).
"""

from __future__ import annotations

import asyncio
import uuid
from datetime import datetime, timezone
from typing import Awaitable, Callable

from app.database.models import JobDTO, JobStatus, JobSummaryDTO, JobType
from app.database.session import MetadataRepository
from app.security.permissions import ActorContext, require_ownership


class JobLimitError(RuntimeError):
    """Raised when concurrency limits or duplicate job guards are triggered."""


class JobService:
    """Coordinates bounded background tasks with cancellation and ownership checks."""

    def __init__(self, repo: MetadataRepository, max_concurrent_jobs: int = 3) -> None:
        self._repo = repo
        self._max_concurrent_jobs = max_concurrent_jobs
        self._semaphore = asyncio.Semaphore(max_concurrent_jobs)
        self._cancel_events: dict[str, asyncio.Event] = {}
        self._tasks: dict[str, asyncio.Task[None]] = {}

    async def create_and_run_job(
        self,
        actor: ActorContext,
        job_type: JobType,
        target_label: str,
        worker: Callable[[JobDTO, asyncio.Event], Awaitable[JobSummaryDTO]],
        on_complete: Callable[[JobDTO], Awaitable[None]] | None = None,
    ) -> JobDTO:
        """Create a bounded job, preventing duplicate concurrent jobs per user."""
        user_active = await self._repo.count_active_jobs(actor.telegram_user_id)
        if user_active >= 1:
            raise JobLimitError("You already have an active job running. Wait or cancel it first.")

        global_active = await self._repo.count_active_jobs()
        if global_active >= self._max_concurrent_jobs * 2:
            raise JobLimitError("System job queue is currently full. Please retry shortly.")

        job = JobDTO(
            job_uid=str(uuid.uuid4())[:12],
            owner_telegram_id=actor.telegram_user_id,
            job_type=job_type,
            status=JobStatus.WAITING,
            target_label=target_label[:120],
            progress_percent=0,
        )
        await self._repo.create_job(job)

        cancel_event = asyncio.Event()
        self._cancel_events[job.job_uid] = cancel_event

        async def _runner() -> None:
            try:
                async with self._semaphore:
                    if cancel_event.is_set():
                        job.status = JobStatus.CANCELLED
                        job.completed_at = datetime.now(timezone.utc)
                        await self._repo.update_job(job)
                        return

                    job.status = JobStatus.RUNNING
                    await self._repo.update_job(job)

                    summary = await worker(job, cancel_event)
                    job.summary = summary
                    if cancel_event.is_set():
                        job.status = JobStatus.CANCELLED
                    elif summary.failed_count > 0 or summary.privacy_restricted > 0 or summary.unavailable_count > 0:
                        job.status = (
                            JobStatus.PARTIALLY_COMPLETED
                            if (summary.valid_count > 0 or summary.invitations_sent > 0)
                            else JobStatus.FAILED
                        )
                    else:
                        job.status = JobStatus.COMPLETED
                    job.progress_percent = 100
                    job.completed_at = datetime.now(timezone.utc)
                    await self._repo.update_job(job)
            except asyncio.CancelledError:
                job.status = JobStatus.CANCELLED
                job.completed_at = datetime.now(timezone.utc)
                await self._repo.update_job(job)
            except Exception as exc:
                job.status = JobStatus.FAILED
                job.error_summary = str(exc)[:250]
                job.completed_at = datetime.now(timezone.utc)
                await self._repo.update_job(job)
            finally:
                self._cancel_events.pop(job.job_uid, None)
                self._tasks.pop(job.job_uid, None)
                if on_complete is not None:
                    try:
                        await on_complete(job)
                    except Exception:
                        pass

        task = asyncio.create_task(_runner())
        self._tasks[job.job_uid] = task
        return job

    async def list_user_jobs(self, actor: ActorContext, category: str = "all") -> list[JobDTO]:
        statuses: set[JobStatus] | None = None
        if category == "active":
            statuses = {JobStatus.CREATED, JobStatus.WAITING, JobStatus.RUNNING}
        elif category == "completed":
            statuses = {JobStatus.COMPLETED, JobStatus.PARTIALLY_COMPLETED}
        elif category == "failed":
            statuses = {JobStatus.FAILED, JobStatus.CANCELLED}
        return await self._repo.list_jobs(owner_telegram_id=actor.telegram_user_id, statuses=statuses)

    async def get_owned_job(self, actor: ActorContext, job_uid: str) -> JobDTO:
        job = await self._repo.get_job(job_uid)
        if job is None:
            raise ValueError("Job not found.")
        require_ownership(actor, job)
        return job

    async def cancel_job(self, actor: ActorContext, job_uid: str) -> JobDTO:
        job = await self.get_owned_job(actor, job_uid)
        if job.status not in {JobStatus.CREATED, JobStatus.WAITING, JobStatus.RUNNING}:
            raise ValueError("Only active or waiting jobs can be cancelled.")
        event = self._cancel_events.get(job_uid)
        if event is not None:
            event.set()
        task = self._tasks.get(job_uid)
        if task is not None and not task.done():
            task.cancel()
        job.status = JobStatus.CANCELLED
        job.completed_at = datetime.now(timezone.utc)
        return await self._repo.update_job(job)

    async def shutdown(self) -> None:
        """Cancel all running background jobs cleanly on shutdown."""
        for event in self._cancel_events.values():
            event.set()
        for task in list(self._tasks.values()):
            task.cancel()
        if self._tasks:
            await asyncio.gather(*self._tasks.values(), return_exceptions=True)

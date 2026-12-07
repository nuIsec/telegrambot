"""Database session management and parameterized repository abstractions."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Protocol

from app.database.models import (
    SQLALCHEMY_AVAILABLE,
    AuditLogDTO,
    ChannelDTO,
    JobDTO,
    JobStatus,
    JobSummaryDTO,
    JobType,
    TelegramAccountDTO,
    UserDTO,
    UserSettingsDTO,
)
from app.utils.redaction import redact_text

if SQLALCHEMY_AVAILABLE:
    from sqlalchemy import select, func
    from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine


def create_db_engine_and_sessionmaker(database_url: str) -> tuple["AsyncEngine", "async_sessionmaker[AsyncSession]"]:
    """Create async SQLAlchemy engine and session maker for MySQL/MariaDB."""
    if not SQLALCHEMY_AVAILABLE:
        raise RuntimeError("SQLAlchemy is required for database connections.")
    engine = create_async_engine(
        database_url,
        pool_pre_ping=True,
        pool_recycle=1800,
        pool_size=10,
        max_overflow=10,
        echo=False,
    )
    maker = async_sessionmaker(engine, expire_on_commit=False)
    return engine, maker


class MetadataRepository(Protocol):
    """Repository protocol enforcing parameterized, user-scoped metadata persistence."""

    async def ping(self) -> bool: ...
    async def upsert_user(self, telegram_user_id: int, username: str | None, first_name: str) -> UserDTO: ...
    async def get_user(self, telegram_user_id: int) -> UserDTO | None: ...
    async def list_users(self, offset: int = 0, limit: int = 10) -> tuple[list[UserDTO], int]: ...
    async def set_user_blocked(self, telegram_user_id: int, blocked: bool) -> UserDTO | None: ...

    async def get_account(self, owner_telegram_id: int) -> TelegramAccountDTO | None: ...
    async def save_account(self, account: TelegramAccountDTO) -> TelegramAccountDTO: ...
    async def delete_account(self, owner_telegram_id: int) -> bool: ...

    async def get_settings(self, owner_telegram_id: int) -> UserSettingsDTO: ...
    async def save_settings(self, settings: UserSettingsDTO) -> UserSettingsDTO: ...

    async def list_channels(self, owner_telegram_id: int) -> list[ChannelDTO]: ...
    async def upsert_channel(self, channel: ChannelDTO) -> ChannelDTO: ...
    async def select_channel(self, owner_telegram_id: int, channel_id: int) -> ChannelDTO | None: ...
    async def delete_channel(self, owner_telegram_id: int, channel_id: int) -> bool: ...

    async def create_job(self, job: JobDTO) -> JobDTO: ...
    async def update_job(self, job: JobDTO) -> JobDTO: ...
    async def get_job(self, job_uid: str) -> JobDTO | None: ...
    async def list_jobs(self, owner_telegram_id: int | None = None, statuses: set[JobStatus] | None = None) -> list[JobDTO]: ...
    async def count_active_jobs(self, owner_telegram_id: int | None = None) -> int: ...

    async def get_maintenance_mode(self) -> bool: ...
    async def set_maintenance_mode(self, enabled: bool) -> bool: ...

    async def add_audit_log(self, entry: AuditLogDTO) -> None: ...
    async def list_audit_logs(self, limit: int = 15) -> list[AuditLogDTO]: ...
    async def get_aggregate_stats(self) -> dict[str, int]: ...


class InMemoryMetadataRepository:
    """Thread/async-safe in-memory metadata repository for testing and standalone validation.

    Notice: Even in this repository, NO uploaded files or extracted ID lists are stored.
    """

    def __init__(self) -> None:
        self._users: dict[int, UserDTO] = {}
        self._accounts: dict[int, TelegramAccountDTO] = {}
        self._settings: dict[int, UserSettingsDTO] = {}
        self._channels: dict[int, ChannelDTO] = {}
        self._next_channel_id = 1
        self._jobs: dict[str, JobDTO] = {}
        self._maintenance_mode = False
        self._audit_logs: list[AuditLogDTO] = []

    async def ping(self) -> bool:
        return True

    async def upsert_user(self, telegram_user_id: int, username: str | None, first_name: str) -> UserDTO:
        now = datetime.now(timezone.utc)
        existing = self._users.get(telegram_user_id)
        if existing is None:
            user = UserDTO(
                telegram_user_id=telegram_user_id,
                username=username,
                first_name=first_name,
                created_at=now,
                last_active_at=now,
            )
            self._users[telegram_user_id] = user
            self._settings.setdefault(telegram_user_id, UserSettingsDTO(owner_telegram_id=telegram_user_id))
            return user
        existing.username = username
        existing.first_name = first_name
        existing.last_active_at = now
        return existing

    async def get_user(self, telegram_user_id: int) -> UserDTO | None:
        return self._users.get(telegram_user_id)

    async def list_users(self, offset: int = 0, limit: int = 10) -> tuple[list[UserDTO], int]:
        all_users = sorted(self._users.values(), key=lambda u: u.created_at, reverse=True)
        return all_users[offset : offset + limit], len(all_users)

    async def set_user_blocked(self, telegram_user_id: int, blocked: bool) -> UserDTO | None:
        user = self._users.get(telegram_user_id)
        if user is None:
            return None
        user.is_blocked = blocked
        return user

    async def get_account(self, owner_telegram_id: int) -> TelegramAccountDTO | None:
        return self._accounts.get(owner_telegram_id)

    async def save_account(self, account: TelegramAccountDTO) -> TelegramAccountDTO:
        self._accounts[account.owner_telegram_id] = account
        return account

    async def delete_account(self, owner_telegram_id: int) -> bool:
        return self._accounts.pop(owner_telegram_id, None) is not None

    async def get_settings(self, owner_telegram_id: int) -> UserSettingsDTO:
        if owner_telegram_id not in self._settings:
            self._settings[owner_telegram_id] = UserSettingsDTO(owner_telegram_id=owner_telegram_id)
        return self._settings[owner_telegram_id]

    async def save_settings(self, settings: UserSettingsDTO) -> UserSettingsDTO:
        self._settings[settings.owner_telegram_id] = settings
        return settings

    async def list_channels(self, owner_telegram_id: int) -> list[ChannelDTO]:
        return [c for c in self._channels.values() if c.owner_telegram_id == owner_telegram_id]

    async def upsert_channel(self, channel: ChannelDTO) -> ChannelDTO:
        for existing in self._channels.values():
            if existing.owner_telegram_id == channel.owner_telegram_id and existing.channel_ref == channel.channel_ref:
                existing.telegram_chat_id = channel.telegram_chat_id
                existing.title = channel.title
                existing.can_invite_users = channel.can_invite_users
                existing.is_admin = channel.is_admin
                existing.verified_at = channel.verified_at
                return existing
        cid = self._next_channel_id
        self._next_channel_id += 1
        created = ChannelDTO(
            id=cid,
            owner_telegram_id=channel.owner_telegram_id,
            channel_ref=channel.channel_ref,
            telegram_chat_id=channel.telegram_chat_id,
            title=channel.title,
            can_invite_users=channel.can_invite_users,
            is_admin=channel.is_admin,
            is_selected=channel.is_selected,
            verified_at=channel.verified_at,
        )
        self._channels[cid] = created
        return created

    async def select_channel(self, owner_telegram_id: int, channel_id: int) -> ChannelDTO | None:
        target = self._channels.get(channel_id)
        if target is None or target.owner_telegram_id != owner_telegram_id:
            return None
        for ch in self._channels.values():
            if ch.owner_telegram_id == owner_telegram_id:
                ch.is_selected = ch.id == channel_id
        return target

    async def delete_channel(self, owner_telegram_id: int, channel_id: int) -> bool:
        target = self._channels.get(channel_id)
        if target is None or target.owner_telegram_id != owner_telegram_id:
            return False
        del self._channels[channel_id]
        return True

    async def create_job(self, job: JobDTO) -> JobDTO:
        self._jobs[job.job_uid] = job
        return job

    async def update_job(self, job: JobDTO) -> JobDTO:
        self._jobs[job.job_uid] = job
        return job

    async def get_job(self, job_uid: str) -> JobDTO | None:
        return self._jobs.get(job_uid)

    async def list_jobs(
        self, owner_telegram_id: int | None = None, statuses: set[JobStatus] | None = None
    ) -> list[JobDTO]:
        items = list(self._jobs.values())
        if owner_telegram_id is not None:
            items = [j for j in items if j.owner_telegram_id == owner_telegram_id]
        if statuses is not None:
            items = [j for j in items if j.status in statuses]
        return sorted(items, key=lambda j: j.created_at, reverse=True)

    async def count_active_jobs(self, owner_telegram_id: int | None = None) -> int:
        active = {JobStatus.CREATED, JobStatus.WAITING, JobStatus.RUNNING}
        return sum(
            1
            for j in self._jobs.values()
            if j.status in active and (owner_telegram_id is None or j.owner_telegram_id == owner_telegram_id)
        )

    async def get_maintenance_mode(self) -> bool:
        return self._maintenance_mode

    async def set_maintenance_mode(self, enabled: bool) -> bool:
        self._maintenance_mode = enabled
        return self._maintenance_mode

    async def add_audit_log(self, entry: AuditLogDTO) -> None:
        sanitized = AuditLogDTO(
            actor_telegram_id=entry.actor_telegram_id,
            action=entry.action,
            outcome=entry.outcome,
            detail=redact_text(entry.detail)[:255],
            created_at=entry.created_at,
        )
        self._audit_logs.append(sanitized)

    async def list_audit_logs(self, limit: int = 15) -> list[AuditLogDTO]:
        return list(reversed(self._audit_logs[-limit:]))

    async def get_aggregate_stats(self) -> dict[str, int]:
        total_users = len(self._users)
        blocked_users = sum(1 for u in self._users.values() if u.is_blocked)
        active_users = total_users - blocked_users
        active_jobs = await self.count_active_jobs()
        completed_jobs = sum(
            1 for j in self._jobs.values() if j.status in {JobStatus.COMPLETED, JobStatus.PARTIALLY_COMPLETED}
        )
        failed_jobs = sum(1 for j in self._jobs.values() if j.status == JobStatus.FAILED)
        return {
            "total_users": total_users,
            "active_users": active_users,
            "blocked_users": blocked_users,
            "active_jobs": active_jobs,
            "completed_jobs": completed_jobs,
            "failed_jobs": failed_jobs,
        }

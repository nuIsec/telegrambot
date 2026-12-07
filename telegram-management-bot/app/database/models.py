"""Database ORM models and domain enums for application metadata.

STRICT NO-FILE-STORAGE INVARIANT:
None of these tables store uploaded CSV/TXT file blobs, original file text,
extracted Telegram ID lists, login OTP codes, or 2FA passwords.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Optional

try:
    from sqlalchemy import (
        BigInteger,
        Boolean,
        DateTime,
        Enum as SAEnum,
        ForeignKey,
        Index,
        Integer,
        String,
        Text,
        UniqueConstraint,
    )
    from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
    SQLALCHEMY_AVAILABLE = True
except ImportError:  # pragma: no cover
    SQLALCHEMY_AVAILABLE = False
    DeclarativeBase = object  # type: ignore[assignment, misc]


class JobType(str, Enum):
    EXTRACTION = "extraction"
    FILE_PROCESSING = "file_processing"
    INVITATION = "invitation"


class JobStatus(str, Enum):
    CREATED = "created"
    WAITING = "waiting"
    RUNNING = "running"
    COMPLETED = "completed"
    PARTIALLY_COMPLETED = "partially_completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class InvitationOutcome(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    INVITATION_SENT = "invitation_sent"
    JOINED = "joined"
    ALREADY_A_MEMBER = "already_a_member"
    NOT_ELIGIBLE = "not_eligible"
    PRIVACY_RESTRICTED = "privacy_restricted"
    PERMISSION_DENIED = "permission_denied"
    FLOOD_WAIT = "flood_wait"
    FAILED = "failed"
    CANCELLED = "cancelled"


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


if SQLALCHEMY_AVAILABLE:
    class Base(DeclarativeBase):
        pass

    class UserRecord(Base):
        __tablename__ = "users"

        id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
        telegram_user_id: Mapped[int] = mapped_column(BigInteger, unique=True, nullable=False, index=True)
        username: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
        first_name: Mapped[str] = mapped_column(String(128), nullable=False, default="")
        is_blocked: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
        daily_job_quota: Mapped[int] = mapped_column(Integer, nullable=False, default=20)
        created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=utcnow)
        last_active_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=utcnow)

        accounts: Mapped[list["TelegramAccountRecord"]] = relationship(back_populates="user", cascade="all, delete-orphan")
        settings: Mapped[Optional["UserSettingsRecord"]] = relationship(back_populates="user", uselist=False, cascade="all, delete-orphan")
        channels: Mapped[list["ChannelRecord"]] = relationship(back_populates="user", cascade="all, delete-orphan")
        jobs: Mapped[list["JobRecord"]] = relationship(back_populates="user", cascade="all, delete-orphan")

    class TelegramAccountRecord(Base):
        __tablename__ = "telegram_accounts"

        id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
        owner_telegram_id: Mapped[int] = mapped_column(
            BigInteger, ForeignKey("users.telegram_user_id", ondelete="CASCADE"), nullable=False, unique=True, index=True
        )
        mtproto_user_id: Mapped[Optional[int]] = mapped_column(BigInteger, nullable=True)
        display_label: Mapped[str] = mapped_column(String(128), nullable=False, default="")
        masked_phone: Mapped[str] = mapped_column(String(32), nullable=False, default="")
        encrypted_session: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
        connection_status: Mapped[str] = mapped_column(String(32), nullable=False, default="disconnected")
        last_error: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
        connected_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
        updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=utcnow, onupdate=utcnow)

        user: Mapped["UserRecord"] = relationship(back_populates="accounts")

    class UserSettingsRecord(Base):
        __tablename__ = "user_settings"

        id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
        owner_telegram_id: Mapped[int] = mapped_column(
            BigInteger, ForeignKey("users.telegram_user_id", ondelete="CASCADE"), nullable=False, unique=True, index=True
        )
        operation_delay_seconds: Mapped[int] = mapped_column(Integer, nullable=False, default=5)
        batch_limit: Mapped[int] = mapped_column(Integer, nullable=False, default=15)
        notify_on_completion: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
        strict_deduplication: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
        updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=utcnow, onupdate=utcnow)

        user: Mapped["UserRecord"] = relationship(back_populates="settings")

    class ChannelRecord(Base):
        __tablename__ = "channels"
        __table_args__ = (
            UniqueConstraint("owner_telegram_id", "channel_ref", name="uq_owner_channel_ref"),
            Index("ix_channels_owner_selected", "owner_telegram_id", "is_selected"),
        )

        id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
        owner_telegram_id: Mapped[int] = mapped_column(
            BigInteger, ForeignKey("users.telegram_user_id", ondelete="CASCADE"), nullable=False, index=True
        )
        channel_ref: Mapped[str] = mapped_column(String(128), nullable=False)
        telegram_chat_id: Mapped[Optional[int]] = mapped_column(BigInteger, nullable=True)
        title: Mapped[str] = mapped_column(String(255), nullable=False, default="")
        can_invite_users: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
        is_admin: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
        is_selected: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
        verified_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
        created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=utcnow)

        user: Mapped["UserRecord"] = relationship(back_populates="channels")

    class JobRecord(Base):
        __tablename__ = "jobs"
        __table_args__ = (
            Index("ix_jobs_owner_status", "owner_telegram_id", "status"),
        )

        id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
        job_uid: Mapped[str] = mapped_column(String(36), unique=True, nullable=False, index=True)
        owner_telegram_id: Mapped[int] = mapped_column(
            BigInteger, ForeignKey("users.telegram_user_id", ondelete="CASCADE"), nullable=False, index=True
        )
        job_type: Mapped[JobType] = mapped_column(SAEnum(JobType), nullable=False)
        status: Mapped[JobStatus] = mapped_column(SAEnum(JobStatus), nullable=False, default=JobStatus.CREATED)
        target_label: Mapped[str] = mapped_column(String(128), nullable=False, default="")
        progress_percent: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
        error_summary: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
        created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=utcnow)
        completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

        user: Mapped["UserRecord"] = relationship(back_populates="jobs")
        summary: Mapped[Optional["JobResultSummaryRecord"]] = relationship(
            back_populates="job", uselist=False, cascade="all, delete-orphan"
        )

    class JobResultSummaryRecord(Base):
        __tablename__ = "job_results_summary"

        id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
        job_id: Mapped[int] = mapped_column(
            Integer, ForeignKey("jobs.id", ondelete="CASCADE"), unique=True, nullable=False
        )
        total_encountered: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
        valid_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
        duplicate_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
        invalid_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
        unavailable_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
        invitations_sent: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
        already_members: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
        privacy_restricted: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
        failed_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

        job: Mapped["JobRecord"] = relationship(back_populates="summary")

    class AdminSettingsRecord(Base):
        __tablename__ = "admin_settings"

        id: Mapped[int] = mapped_column(Integer, primary_key=True, default=1)
        maintenance_mode: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
        global_max_concurrent_jobs: Mapped[int] = mapped_column(Integer, nullable=False, default=3)
        updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=utcnow, onupdate=utcnow)

    class AuditLogRecord(Base):
        __tablename__ = "audit_logs"

        id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
        actor_telegram_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True)
        action: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
        outcome: Mapped[str] = mapped_column(String(32), nullable=False)
        detail: Mapped[str] = mapped_column(String(255), nullable=False, default="")
        created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=utcnow)


# Lightweight domain dataclasses used across services and tests regardless of SQLAlchemy runtime presence
@dataclass
class UserDTO:
    telegram_user_id: int
    username: str | None = None
    first_name: str = ""
    is_blocked: bool = False
    daily_job_quota: int = 20
    created_at: datetime = field(default_factory=utcnow)
    last_active_at: datetime = field(default_factory=utcnow)


@dataclass
class TelegramAccountDTO:
    owner_telegram_id: int
    mtproto_user_id: int | None = None
    display_label: str = ""
    masked_phone: str = ""
    encrypted_session: str | None = None
    connection_status: str = "disconnected"
    last_error: str | None = None
    connected_at: datetime | None = None


@dataclass
class UserSettingsDTO:
    owner_telegram_id: int
    operation_delay_seconds: int = 5
    batch_limit: int = 15
    notify_on_completion: bool = True
    strict_deduplication: bool = True


@dataclass
class ChannelDTO:
    id: int
    owner_telegram_id: int
    channel_ref: str
    telegram_chat_id: int | None = None
    title: str = ""
    can_invite_users: bool = False
    is_admin: bool = False
    is_selected: bool = False
    verified_at: datetime | None = None


@dataclass
class JobSummaryDTO:
    total_encountered: int = 0
    valid_count: int = 0
    duplicate_count: int = 0
    invalid_count: int = 0
    unavailable_count: int = 0
    invitations_sent: int = 0
    already_members: int = 0
    privacy_restricted: int = 0
    failed_count: int = 0


@dataclass
class JobDTO:
    job_uid: str
    owner_telegram_id: int
    job_type: JobType
    status: JobStatus = JobStatus.CREATED
    target_label: str = ""
    progress_percent: int = 0
    error_summary: str | None = None
    created_at: datetime = field(default_factory=utcnow)
    completed_at: datetime | None = None
    summary: JobSummaryDTO = field(default_factory=JobSummaryDTO)


@dataclass
class AuditLogDTO:
    actor_telegram_id: int
    action: str
    outcome: str
    detail: str = ""
    created_at: datetime = field(default_factory=utcnow)

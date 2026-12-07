"""Shared dependency container and lightweight in-memory wizard state store."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from app.config import Settings
from app.database.session import MetadataRepository
from app.services.account_service import AccountService
from app.services.channel_service import ChannelService
from app.services.extraction_service import ExtractionService
from app.services.file_service import InMemoryBufferStore, InMemoryFileService
from app.services.invitation_service import InvitationService
from app.services.job_service import JobService
from app.services.user_service import UserService


@dataclass
class ConversationStateStore:
    """Ephemeral per-user state for multi-step Telegram commands/callbacks."""

    _states: dict[int, tuple[str, dict[str, Any]]] = field(default_factory=dict)

    def set(self, user_id: int, state: str, **payload: Any) -> None:
        self._states[user_id] = (state, payload)

    def get(self, user_id: int) -> tuple[str, dict[str, Any]] | None:
        return self._states.get(user_id)

    def clear(self, user_id: int) -> None:
        self._states.pop(user_id, None)


@dataclass
class AppServices:
    """Service container injected into bot handlers and tests."""

    settings: Settings
    repo: MetadataRepository
    user_service: UserService
    account_service: AccountService
    buffer_store: InMemoryBufferStore
    file_service: InMemoryFileService
    extraction_service: ExtractionService
    channel_service: ChannelService
    job_service: JobService
    invitation_service: InvitationService
    states: ConversationStateStore = field(default_factory=ConversationStateStore)


async def respond_message(message_or_cb: Any, text: str, reply_markup: Any = None, edit: bool = False) -> None:
    """Unified helper to send or edit a Telegram message across aiogram and test doubles."""
    if edit and hasattr(message_or_cb, "message") and message_or_cb.message is not None:
        msg = message_or_cb.message
        if hasattr(msg, "edit_text"):
            await msg.edit_text(text, reply_markup=reply_markup, parse_mode="HTML")
            return
    if hasattr(message_or_cb, "answer"):
        await message_or_cb.answer(text, reply_markup=reply_markup, parse_mode="HTML")
    elif hasattr(message_or_cb, "message") and message_or_cb.message is not None:
        await message_or_cb.message.answer(text, reply_markup=reply_markup, parse_mode="HTML")

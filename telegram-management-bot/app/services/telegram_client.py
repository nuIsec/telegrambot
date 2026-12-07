"""Authorized MTProto client adapter using in-memory Telethon StringSession.

NEVER creates .session SQLite files on disk and NEVER persists credentials.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from app.database.models import InvitationOutcome

try:
    from telethon import TelegramClient
    from telethon.errors import (
        ChannelPrivateError,
        ChatAdminRequiredError,
        FloodWaitError as TelethonFloodWait,
        PeerFloodError,
        UserAlreadyParticipantError,
        UserNotMutualContactError,
        UserPrivacyRestrictedError,
    )
    from telethon.sessions import StringSession
    from telethon.tl.functions.channels import InviteToChannelRequest
    from telethon.tl.functions.messages import ExportChatInviteRequest
    TELETHON_AVAILABLE = True
except ImportError:  # pragma: no cover
    TELETHON_AVAILABLE = False


class MTProtoError(RuntimeError):
    """Base MTProto adapter error."""


class MTProtoFloodWaitError(MTProtoError):
    def __init__(self, seconds: int) -> None:
        self.seconds = seconds
        super().__init__(f"Telegram rate limit active ({seconds}s).")


class MTProtoSessionExpiredError(MTProtoError):
    """Raised when an encrypted session string is no longer authorized."""


class MTProtoPermissionError(MTProtoError):
    """Raised when the connected account lacks required chat privileges."""


@dataclass(frozen=True)
class AccountIdentity:
    mtproto_user_id: int
    display_label: str
    masked_phone: str


@dataclass(frozen=True)
class ChannelPermissionsInfo:
    telegram_chat_id: int
    title: str
    is_admin: bool
    can_invite_users: bool


@dataclass(frozen=True)
class ExtractionBatchResult:
    total_encountered: int
    participant_ids: list[int]
    unavailable_count: int
    invalid_count: int
    partial_reason: str | None = None


class MTProtoClientAdapter(Protocol):
    """Protocol abstracting Telethon MTProto operations for safe DI and testing."""

    async def verify_connection(self, session_string: str) -> AccountIdentity: ...
    async def get_channel_permissions(self, session_string: str, channel_ref: str) -> ChannelPermissionsInfo: ...
    async def extract_authorized_participants(
        self, session_string: str, group_ref: str, active_only: bool, limit: int
    ) -> ExtractionBatchResult: ...
    async def invite_consented_user(
        self, session_string: str, channel_ref: str, target_user_id: int
    ) -> InvitationOutcome: ...
    async def create_opt_in_invite_link(self, session_string: str, channel_ref: str) -> str: ...


def mask_phone(phone: str | None) -> str:
    """Return privacy-safe masked phone string (e.g. +1***4567)."""
    digits = "".join(ch for ch in (phone or "") if ch.isdigit())
    if len(digits) < 6:
        return "***"
    return f"+{digits[:2]}***{digits[-4:]}"


class TelethonMTProtoAdapter:
    """Production Telethon MTProto adapter using RAM-only StringSession."""

    def __init__(self, api_id: int, api_hash: str) -> None:
        self._api_id = api_id
        self._api_hash = api_hash

    def _build_client(self, session_string: str) -> "TelegramClient":
        if not TELETHON_AVAILABLE:
            raise MTProtoError("Telethon is not installed in the current environment.")
        return TelegramClient(StringSession(session_string), self._api_id, self._api_hash)

    async def verify_connection(self, session_string: str) -> AccountIdentity:
        client = self._build_client(session_string)
        await client.connect()
        try:
            if not await client.is_user_authorized():
                raise MTProtoSessionExpiredError("Telegram session is expired or revoked.")
            me = await client.get_me()
            label = f"@{me.username}" if getattr(me, "username", None) else (getattr(me, "first_name", "") or "User")
            return AccountIdentity(
                mtproto_user_id=int(me.id),
                display_label=label,
                masked_phone=mask_phone(getattr(me, "phone", None)),
            )
        finally:
            await client.disconnect()

    async def get_channel_permissions(self, session_string: str, channel_ref: str) -> ChannelPermissionsInfo:
        client = self._build_client(session_string)
        await client.connect()
        try:
            if not await client.is_user_authorized():
                raise MTProtoSessionExpiredError("Telegram session is expired or revoked.")
            entity = await client.get_entity(channel_ref)
            perms = await client.get_permissions(entity, "me")
            is_admin = bool(getattr(perms, "is_admin", False) or getattr(perms, "is_creator", False))
            can_invite = bool(getattr(perms, "invite_users", False) or getattr(perms, "is_creator", False))
            return ChannelPermissionsInfo(
                telegram_chat_id=int(entity.id),
                title=str(getattr(entity, "title", channel_ref)),
                is_admin=is_admin,
                can_invite_users=can_invite,
            )
        except ChannelPrivateError as exc:
            raise MTProtoPermissionError("Channel is private or account lacks access.") from exc
        finally:
            await client.disconnect()

    async def extract_authorized_participants(
        self, session_string: str, group_ref: str, active_only: bool, limit: int
    ) -> ExtractionBatchResult:
        client = self._build_client(session_string)
        await client.connect()
        ids: list[int] = []
        total_encountered = 0
        unavailable_count = 0
        partial_reason: str | None = None
        try:
            if not await client.is_user_authorized():
                raise MTProtoSessionExpiredError("Telegram session is expired or revoked.")
            entity = await client.get_entity(group_ref)
            async for user in client.iter_participants(entity, limit=limit):
                total_encountered += 1
                if getattr(user, "bot", False) or getattr(user, "deleted", False):
                    unavailable_count += 1
                    continue
                if active_only:
                    status_name = type(getattr(user, "status", None)).__name__
                    if status_name not in {"UserStatusOnline", "UserStatusRecently", "UserStatusLastWeek"}:
                        unavailable_count += 1
                        continue
                ids.append(int(user.id))
        except TelethonFloodWait as exc:
            partial_reason = f"Stopped early due to Telegram FloodWait ({exc.seconds}s)."
        except ChatAdminRequiredError:
            partial_reason = "Participant list restricted by group privacy settings."
        except ChannelPrivateError as exc:
            raise MTProtoPermissionError("Target group/channel is private or inaccessible.") from exc
        finally:
            await client.disconnect()

        return ExtractionBatchResult(
            total_encountered=total_encountered,
            participant_ids=ids,
            unavailable_count=unavailable_count,
            invalid_count=0,
            partial_reason=partial_reason,
        )

    async def invite_consented_user(
        self, session_string: str, channel_ref: str, target_user_id: int
    ) -> InvitationOutcome:
        client = self._build_client(session_string)
        await client.connect()
        try:
            if not await client.is_user_authorized():
                raise MTProtoSessionExpiredError("Telegram session is expired or revoked.")
            channel = await client.get_entity(channel_ref)
            user_entity = await client.get_input_entity(target_user_id)
            await client(InviteToChannelRequest(channel=channel, users=[user_entity]))
            return InvitationOutcome.INVITATION_SENT
        except UserAlreadyParticipantError:
            return InvitationOutcome.ALREADY_A_MEMBER
        except UserPrivacyRestrictedError:
            return InvitationOutcome.PRIVACY_RESTRICTED
        except UserNotMutualContactError:
            return InvitationOutcome.NOT_ELIGIBLE
        except ChatAdminRequiredError:
            return InvitationOutcome.PERMISSION_DENIED
        except (TelethonFloodWait, PeerFloodError):
            return InvitationOutcome.FLOOD_WAIT
        except Exception:
            return InvitationOutcome.FAILED
        finally:
            await client.disconnect()

    async def create_opt_in_invite_link(self, session_string: str, channel_ref: str) -> str:
        client = self._build_client(session_string)
        await client.connect()
        try:
            if not await client.is_user_authorized():
                raise MTProtoSessionExpiredError("Telegram session is expired or revoked.")
            channel = await client.get_entity(channel_ref)
            exported = await client(ExportChatInviteRequest(peer=channel))
            return str(getattr(exported, "link", ""))
        except ChatAdminRequiredError as exc:
            raise MTProtoPermissionError("Administrator invite link permission required.") from exc
        finally:
            await client.disconnect()

"""Channel registration, permission verification, and destination selection."""

from __future__ import annotations

from datetime import datetime, timezone

from app.database.models import AuditLogDTO, ChannelDTO
from app.database.session import MetadataRepository
from app.security.permissions import ActorContext, require_ownership
from app.security.validation import validate_channel_reference
from app.services.account_service import AccountService
from app.services.telegram_client import MTProtoClientAdapter


class ChannelService:
    """Manages user-owned channels and verifies real MTProto admin/invite rights."""

    def __init__(
        self,
        repo: MetadataRepository,
        account_service: AccountService,
        mtproto: MTProtoClientAdapter,
    ) -> None:
        self._repo = repo
        self._account_service = account_service
        self._mtproto = mtproto

    async def list_user_channels(self, actor: ActorContext) -> list[ChannelDTO]:
        return await self._repo.list_channels(actor.telegram_user_id)

    async def get_selected_channel(self, actor: ActorContext) -> ChannelDTO | None:
        channels = await self._repo.list_channels(actor.telegram_user_id)
        for ch in channels:
            if ch.is_selected:
                return ch
        return None

    async def register_and_verify_channel(self, actor: ActorContext, raw_ref: str) -> ChannelDTO:
        normalized = validate_channel_reference(raw_ref)
        session_str = await self._account_service.get_decrypted_session(actor.telegram_user_id)
        perms = await self._mtproto.get_channel_permissions(session_str, normalized)
        existing_channels = await self._repo.list_channels(actor.telegram_user_id)
        dto = ChannelDTO(
            id=0,
            owner_telegram_id=actor.telegram_user_id,
            channel_ref=normalized,
            telegram_chat_id=perms.telegram_chat_id,
            title=perms.title,
            can_invite_users=perms.can_invite_users,
            is_admin=perms.is_admin,
            is_selected=len(existing_channels) == 0,
            verified_at=datetime.now(timezone.utc),
        )
        saved = await self._repo.upsert_channel(dto)
        await self._repo.add_audit_log(
            AuditLogDTO(
                actor.telegram_user_id,
                "channel_verify",
                "success",
                f"ref={normalized} admin={perms.is_admin} invite={perms.can_invite_users}",
            )
        )
        return saved

    async def verify_selected_channel(self, actor: ActorContext) -> ChannelDTO:
        selected = await self.get_selected_channel(actor)
        if selected is None:
            raise ValueError("No destination channel selected.")
        require_ownership(actor, selected)
        return await self.register_and_verify_channel(actor, selected.channel_ref)

    async def select_channel(self, actor: ActorContext, channel_id: int) -> ChannelDTO:
        channels = await self._repo.list_channels(actor.telegram_user_id)
        target = next((c for c in channels if c.id == channel_id), None)
        if target is None:
            raise ValueError("Channel not found in your workspace.")
        require_ownership(actor, target)
        updated = await self._repo.select_channel(actor.telegram_user_id, channel_id)
        if updated is None:
            raise ValueError("Failed to select destination channel.")
        return updated

    async def remove_channel(self, actor: ActorContext, channel_id: int) -> bool:
        channels = await self._repo.list_channels(actor.telegram_user_id)
        target = next((c for c in channels if c.id == channel_id), None)
        if target is None:
            raise ValueError("Channel not found in your workspace.")
        require_ownership(actor, target)
        return await self._repo.delete_channel(actor.telegram_user_id, channel_id)

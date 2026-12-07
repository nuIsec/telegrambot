"""User workspace, settings, and admin management service."""

from __future__ import annotations

from app.database.models import AuditLogDTO, UserDTO, UserSettingsDTO
from app.database.session import MetadataRepository
from app.security.permissions import ActorContext, is_authorized_admin, require_admin


class UserService:
    """Manages multi-user isolation, settings, blocking, and admin overview."""

    def __init__(self, repo: MetadataRepository, admin_id: int, max_batch_limit: int = 25, min_delay: int = 3) -> None:
        self._repo = repo
        self._admin_id = admin_id
        self._max_batch_limit = max_batch_limit
        self._min_delay = min_delay

    async def resolve_actor(self, telegram_user_id: int, username: str | None, first_name: str) -> ActorContext:
        user = await self._repo.upsert_user(telegram_user_id, username, first_name)
        maintenance = await self._repo.get_maintenance_mode()
        return ActorContext(
            telegram_user_id=user.telegram_user_id,
            is_admin=is_authorized_admin(user.telegram_user_id, self._admin_id),
            is_blocked=user.is_blocked,
            maintenance_mode=maintenance,
        )

    async def get_settings(self, owner_telegram_id: int) -> UserSettingsDTO:
        return await self._repo.get_settings(owner_telegram_id)

    async def cycle_delay(self, owner_telegram_id: int) -> UserSettingsDTO:
        settings = await self._repo.get_settings(owner_telegram_id)
        options = [d for d in (3, 5, 8, 12, 15) if d >= self._min_delay] or [self._min_delay]
        idx = options.index(settings.operation_delay_seconds) if settings.operation_delay_seconds in options else -1
        settings.operation_delay_seconds = options[(idx + 1) % len(options)]
        return await self._repo.save_settings(settings)

    async def cycle_batch_limit(self, owner_telegram_id: int) -> UserSettingsDTO:
        settings = await self._repo.get_settings(owner_telegram_id)
        options = [b for b in (5, 10, 15, 20, 25) if b <= self._max_batch_limit] or [self._max_batch_limit]
        idx = options.index(settings.batch_limit) if settings.batch_limit in options else -1
        settings.batch_limit = options[(idx + 1) % len(options)]
        return await self._repo.save_settings(settings)

    async def toggle_notifications(self, owner_telegram_id: int) -> UserSettingsDTO:
        settings = await self._repo.get_settings(owner_telegram_id)
        settings.notify_on_completion = not settings.notify_on_completion
        return await self._repo.save_settings(settings)

    async def toggle_deduplication(self, owner_telegram_id: int) -> UserSettingsDTO:
        settings = await self._repo.get_settings(owner_telegram_id)
        settings.strict_deduplication = not settings.strict_deduplication
        return await self._repo.save_settings(settings)

    async def admin_list_users(self, actor: ActorContext, page: int = 0, page_size: int = 6) -> tuple[list[UserDTO], int]:
        require_admin(actor, self._admin_id)
        return await self._repo.list_users(offset=page * page_size, limit=page_size)

    async def admin_toggle_block(self, actor: ActorContext, target_user_id: int) -> UserDTO | None:
        require_admin(actor, self._admin_id)
        if target_user_id == self._admin_id:
            raise ValueError("Cannot block the configured primary administrator.")
        user = await self._repo.get_user(target_user_id)
        if user is None:
            return None
        updated = await self._repo.set_user_blocked(target_user_id, not user.is_blocked)
        await self._repo.add_audit_log(
            AuditLogDTO(
                actor.telegram_user_id,
                "admin_block_toggle",
                "success",
                f"user={target_user_id} blocked={updated.is_blocked if updated else 'none'}",
            )
        )
        return updated

    async def admin_toggle_maintenance(self, actor: ActorContext) -> bool:
        require_admin(actor, self._admin_id)
        current = await self._repo.get_maintenance_mode()
        new_val = await self._repo.set_maintenance_mode(not current)
        await self._repo.add_audit_log(
            AuditLogDTO(actor.telegram_user_id, "admin_maintenance", "success", f"enabled={new_val}")
        )
        return new_val

    async def admin_stats_and_health(self, actor: ActorContext) -> dict[str, object]:
        require_admin(actor, self._admin_id)
        db_ok = await self._repo.ping()
        stats = await self._repo.get_aggregate_stats()
        maintenance = await self._repo.get_maintenance_mode()
        return {
            **stats,
            "db_connected": db_ok,
            "maintenance_mode": maintenance,
        }

    async def admin_audit_logs(self, actor: ActorContext, limit: int = 10) -> list[AuditLogDTO]:
        require_admin(actor, self._admin_id)
        return await self._repo.list_audit_logs(limit=limit)

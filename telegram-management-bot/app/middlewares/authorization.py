"""Authorization middleware resolving ActorContext and enforcing ADMIN_ID."""

from __future__ import annotations

from typing import Any, Awaitable, Callable

from app.security.permissions import ActorContext, AuthorizationError, require_active_user
from app.services.user_service import UserService


class AuthorizationMiddleware:
    """Resolves the caller's workspace actor and enforces block/maintenance policies."""

    def __init__(self, user_service: UserService) -> None:
        self._user_service = user_service

    async def __call__(
        self,
        handler: Callable[[Any, dict[str, Any]], Awaitable[Any]],
        event: Any,
        data: dict[str, Any],
    ) -> Any:
        from_user = getattr(event, "from_user", None)
        if from_user is None:
            return None

        actor: ActorContext = await self._user_service.resolve_actor(
            telegram_user_id=int(from_user.id),
            username=getattr(from_user, "username", None),
            first_name=getattr(from_user, "first_name", "") or "",
        )
        require_active_user(actor)
        data["actor"] = actor
        return await handler(event, data)

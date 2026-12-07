"""Role-based access control, ownership checks, and admin authorization."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class AuthorizationError(PermissionError):
    """Raised when an actor attempts an unauthorized or cross-user operation."""


class OwnedResource(Protocol):
    """Protocol for resources scoped to a specific Telegram user."""

    owner_telegram_id: int


@dataclass(frozen=True)
class ActorContext:
    """Authenticated Telegram caller context resolved on every update/callback."""

    telegram_user_id: int
    is_admin: bool
    is_blocked: bool
    maintenance_mode: bool = False


def is_authorized_admin(telegram_user_id: int, configured_admin_id: int) -> bool:
    """Independently verify whether a Telegram user ID matches ADMIN_ID."""
    if configured_admin_id <= 0 or telegram_user_id <= 0:
        return False
    return telegram_user_id == configured_admin_id


def require_admin(actor: ActorContext, configured_admin_id: int) -> None:
    """Enforce admin-only access; never rely solely on hidden UI buttons."""
    if actor.is_blocked:
        raise AuthorizationError("Your account is suspended.")
    if not is_authorized_admin(actor.telegram_user_id, configured_admin_id):
        raise AuthorizationError("Administrator privileges required.")


def require_active_user(actor: ActorContext) -> None:
    """Ensure the user is not blocked and respect maintenance mode for non-admins."""
    if actor.is_blocked:
        raise AuthorizationError("Your account has been restricted by an administrator.")
    if actor.maintenance_mode and not actor.is_admin:
        raise AuthorizationError("The service is currently in maintenance mode. Please try again later.")


def require_ownership(actor: ActorContext, resource: OwnedResource) -> None:
    """Prevent Insecure Direct Object References (IDOR) across user workspaces."""
    if resource.owner_telegram_id != actor.telegram_user_id:
        raise AuthorizationError("Access denied: you do not own this resource.")

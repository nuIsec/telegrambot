"""Telegram MTProto Account Management Service.

Never collects OTP codes or 2FA passwords inside bot chat messages.
Generates short-lived, HMAC-signed HTTPS portal tokens for out-of-band login
and stores only AES-256-GCM encrypted session strings bound to owner_telegram_id.
"""

from __future__ import annotations

import hashlib
import hmac
import secrets
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from urllib.parse import urlencode

from app.database.models import AuditLogDTO, TelegramAccountDTO
from app.database.session import MetadataRepository
from app.security.encryption import AEADProvider, EncryptionError
from app.services.telegram_client import MTProtoClientAdapter, MTProtoError


@dataclass(frozen=True)
class AuthLinkChallenge:
    portal_url: str
    expires_in_seconds: int
    state_id: str


class AccountService:
    """Manages encrypted user MTProto links without exposing credentials."""

    def __init__(
        self,
        repo: MetadataRepository,
        encryptor: AEADProvider,
        mtproto: MTProtoClientAdapter,
        auth_base_url: str,
        auth_secret: str,
        auth_ttl_seconds: int = 300,
    ) -> None:
        self._repo = repo
        self._encryptor = encryptor
        self._mtproto = mtproto
        self._auth_base_url = auth_base_url.rstrip("/")
        self._auth_secret = auth_secret.encode("utf-8")
        self._auth_ttl_seconds = auth_ttl_seconds
        self._pending_states: dict[str, tuple[int, float]] = {}

    def create_auth_portal_link(self, owner_telegram_id: int) -> AuthLinkChallenge:
        """Issue a short-lived, CSRF-protected HTTPS portal URL for MTProto sign-in."""
        self._evict_expired_states()
        nonce = secrets.token_urlsafe(16)
        expires_at = int(time.time()) + self._auth_ttl_seconds
        payload = f"{owner_telegram_id}:{expires_at}:{nonce}"
        sig = hmac.new(self._auth_secret, payload.encode("utf-8"), hashlib.sha256).hexdigest()
        self._pending_states[nonce] = (owner_telegram_id, float(expires_at))

        query = urlencode({"state": nonce, "exp": str(expires_at), "sig": sig})
        return AuthLinkChallenge(
            portal_url=f"{self._auth_base_url}/auth/telegram?{query}",
            expires_in_seconds=self._auth_ttl_seconds,
            state_id=nonce,
        )

    async def complete_auth_portal_callback(
        self, owner_telegram_id: int, state: str, sig: str, exp: int, session_string: str
    ) -> TelegramAccountDTO:
        """Verify HMAC signature, ownership, and TTL before encrypting and saving session."""
        self._evict_expired_states()
        pending = self._pending_states.pop(state, None)
        if pending is None or pending[0] != owner_telegram_id or time.time() > exp:
            raise ValueError("Authentication token is expired, already used, or mismatched.")

        expected_payload = f"{owner_telegram_id}:{exp}:{state}"
        expected_sig = hmac.new(self._auth_secret, expected_payload.encode("utf-8"), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(sig, expected_sig):
            raise ValueError("Authentication signature verification failed.")

        identity = await self._mtproto.verify_connection(session_string)
        encrypted = self._encryptor.encrypt_session(session_string, owner_telegram_id)
        dto = TelegramAccountDTO(
            owner_telegram_id=owner_telegram_id,
            mtproto_user_id=identity.mtproto_user_id,
            display_label=identity.display_label,
            masked_phone=identity.masked_phone,
            encrypted_session=encrypted,
            connection_status="connected",
            last_error=None,
            connected_at=datetime.now(timezone.utc),
        )
        await self._repo.save_account(dto)
        await self._repo.add_audit_log(
            AuditLogDTO(owner_telegram_id, "account_link", "success", "Encrypted MTProto session linked")
        )
        return dto

    async def get_status(self, owner_telegram_id: int) -> TelegramAccountDTO:
        existing = await self._repo.get_account(owner_telegram_id)
        if existing is None:
            return TelegramAccountDTO(owner_telegram_id=owner_telegram_id, connection_status="disconnected")
        return existing

    async def verify_and_reconnect(self, owner_telegram_id: int) -> TelegramAccountDTO:
        account = await self._repo.get_account(owner_telegram_id)
        if account is None or not account.encrypted_session:
            raise ValueError("No linked Telegram account found. Start linking first.")
        try:
            session_str = self._encryptor.decrypt_session(account.encrypted_session, owner_telegram_id)
            identity = await self._mtproto.verify_connection(session_str)
            account.mtproto_user_id = identity.mtproto_user_id
            account.display_label = identity.display_label
            account.masked_phone = identity.masked_phone
            account.connection_status = "connected"
            account.last_error = None
            await self._repo.save_account(account)
            return account
        except (EncryptionError, MTProtoError) as exc:
            account.connection_status = "error"
            account.last_error = str(exc)[:250]
            await self._repo.save_account(account)
            raise

    async def get_decrypted_session(self, owner_telegram_id: int) -> str:
        account = await self._repo.get_account(owner_telegram_id)
        if account is None or not account.encrypted_session or account.connection_status != "connected":
            raise ValueError("Your MTProto account is not connected.")
        return self._encryptor.decrypt_session(account.encrypted_session, owner_telegram_id)

    async def disconnect(self, owner_telegram_id: int) -> bool:
        removed = await self._repo.delete_account(owner_telegram_id)
        await self._repo.add_audit_log(
            AuditLogDTO(owner_telegram_id, "account_disconnect", "success" if removed else "noop", "Session wiped")
        )
        return removed

    def _evict_expired_states(self) -> None:
        now = time.time()
        expired = [k for k, (_, exp) in self._pending_states.items() if now > exp]
        for k in expired:
            self._pending_states.pop(k, None)

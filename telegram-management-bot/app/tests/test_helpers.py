"""Shared test doubles and fixtures (strictly for automated unit/mock tests)."""

from __future__ import annotations

import base64
import hashlib
import hmac
import os
from dataclasses import dataclass, field
from typing import Any

from app.bot import CallbackDispatcher, build_services
from app.config import Settings
from app.database.models import InvitationOutcome
from app.handlers.context import AppServices
from app.security.encryption import AEADProvider
from app.services.telegram_client import (
    AccountIdentity,
    ChannelPermissionsInfo,
    ExtractionBatchResult,
    MTProtoClientAdapter,
)


class MockAEADProvider(AEADProvider):
    """Deterministic authenticated test cipher (NOT for production; prod uses AES-256-GCM)."""

    def __init__(self, secret: bytes = b"test_only_key_material_32_bytes!") -> None:
        self._secret = secret

    def encrypt_session(self, plaintext: str, owner_telegram_id: int) -> str:
        raw = plaintext.encode("utf-8")
        keystream = hashlib.sha256(self._secret + str(owner_telegram_id).encode("utf-8")).digest()
        masked = bytes(b ^ keystream[i % len(keystream)] for i, b in enumerate(raw))
        tag = hmac.new(self._secret, f"{owner_telegram_id}:".encode("utf-8") + masked, hashlib.sha256).hexdigest()[:16]
        return f"testv1:{tag}:{base64.urlsafe_b64encode(masked).decode('ascii')}"

    def decrypt_session(self, ciphertext: str, owner_telegram_id: int) -> str:
        _, tag, b64 = ciphertext.split(":", 2)
        masked = base64.urlsafe_b64decode(b64.encode("ascii"))
        expected = hmac.new(self._secret, f"{owner_telegram_id}:".encode("utf-8") + masked, hashlib.sha256).hexdigest()[:16]
        if not hmac.compare_digest(tag, expected):
            raise ValueError("Tampered ciphertext or wrong owner.")
        keystream = hashlib.sha256(self._secret + str(owner_telegram_id).encode("utf-8")).digest()
        raw = bytes(b ^ keystream[i % len(keystream)] for i, b in enumerate(masked))
        return raw.decode("utf-8")


class MockMTProtoAdapter(MTProtoClientAdapter):
    """Mocked MTProto adapter simulating Telegram responses without network calls."""

    def __init__(self) -> None:
        self.invite_outcomes: dict[int, InvitationOutcome] = {}
        self.channel_is_admin: bool = True
        self.channel_can_invite: bool = True
        self.extracted_ids: list[int] = [100001, 100002, 100002, 100003]

    async def verify_connection(self, session_string: str) -> AccountIdentity:
        if session_string == "expired":
            raise RuntimeError("Session expired")
        return AccountIdentity(mtproto_user_id=5550001, display_label="@mock_user", masked_phone="+15***9900")

    async def get_channel_permissions(self, session_string: str, channel_ref: str) -> ChannelPermissionsInfo:
        return ChannelPermissionsInfo(
            telegram_chat_id=-1001234567890,
            title="Mock Target Channel",
            is_admin=self.channel_is_admin,
            can_invite_users=self.channel_can_invite,
        )

    async def extract_authorized_participants(
        self, session_string: str, group_ref: str, active_only: bool, limit: int
    ) -> ExtractionBatchResult:
        ids = self.extracted_ids[:limit]
        if active_only:
            ids = ids[:2]
        return ExtractionBatchResult(
            total_encountered=len(ids) + 1,
            participant_ids=ids,
            unavailable_count=1,
            invalid_count=0,
        )

    async def invite_consented_user(
        self, session_string: str, channel_ref: str, target_user_id: int
    ) -> InvitationOutcome:
        return self.invite_outcomes.get(target_user_id, InvitationOutcome.INVITATION_SENT)

    async def create_opt_in_invite_link(self, session_string: str, channel_ref: str) -> str:
        return "https://t.me/+MockOptInInviteLink123"


@dataclass
class FakeUser:
    id: int
    username: str = "test_user"
    first_name: str = "Test"


@dataclass
class FakeMessage:
    from_user: FakeUser
    text: str = ""
    responses: list[tuple[str, Any]] = field(default_factory=list)
    deleted: bool = False

    async def answer(self, text: str, reply_markup: Any = None, parse_mode: str | None = None) -> None:
        self.responses.append((text, reply_markup))

    async def edit_text(self, text: str, reply_markup: Any = None, parse_mode: str | None = None) -> None:
        self.responses.append((text, reply_markup))

    async def delete(self) -> None:
        self.deleted = True


@dataclass
class FakeCallback:
    from_user: FakeUser
    data: str
    message: FakeMessage
    answers: list[tuple[str | None, bool]] = field(default_factory=list)

    async def answer(self, text: str | None = None, show_alert: bool = False) -> None:
        self.answers.append((text, show_alert))


def make_test_settings(admin_id: int = 999999) -> Settings:
    key = base64.urlsafe_b64encode(os.urandom(32)).decode("ascii")
    return Settings.from_env({
        "APP_ENV": "test",
        "APP_DEBUG": "false",
        "BOT_USERNAME": "@test_mgmt_bot",
        "BOT_TOKEN": "123456:TEST_BOT_TOKEN_PLACEHOLDER_NOT_REAL",
        "ADMIN_ID": str(admin_id),
        "TELEGRAM_API_ID": "1234567",
        "TELEGRAM_API_HASH": "0123456789abcdef0123456789abcdef",
        "DATABASE_HOST": "localhost",
        "DATABASE_PORT": "3306",
        "DATABASE_NAME": "test_db",
        "DATABASE_USER": "test_user",
        "DATABASE_PASSWORD": "test_password_placeholder",
        "ENCRYPTION_KEY": key,
        "MAX_FILE_SIZE_MB": "1",
        "MAX_RECORDS_PER_FILE": "100",
        "MAX_CONCURRENT_JOBS": "2",
        "INVITATION_BATCH_LIMIT": "10",
        "MIN_OPERATION_DELAY_SECONDS": "1",
        "SESSION_AUTH_BASE_URL": "https://auth.example.com",
        "SESSION_AUTH_SECRET": "test_session_auth_secret_value",
    })


def make_test_container(admin_id: int = 999999) -> tuple[AppServices, CallbackDispatcher, MockMTProtoAdapter]:
    settings = make_test_settings(admin_id=admin_id)
    mtproto = MockMTProtoAdapter()
    services = build_services(settings=settings, encryptor=MockAEADProvider(), mtproto=mtproto)
    dispatcher = CallbackDispatcher(services)
    return services, dispatcher, mtproto

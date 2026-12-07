"""Authenticated encryption for persistent Telegram MTProto session strings.

Uses AES-256-GCM with per-record 96-bit random nonces and Associated Data (AAD)
bound to the owning Telegram user ID so ciphertexts cannot be replayed across users.
"""

from __future__ import annotations

import base64
import os
from typing import Protocol

try:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
except ImportError:  # pragma: no cover - handled cleanly when cryptography is absent
    AESGCM = None  # type: ignore[assignment]


class EncryptionError(RuntimeError):
    """Raised when encryption, decryption, or key validation fails."""


class AEADProvider(Protocol):
    """Protocol for authenticated encryption providers."""

    def encrypt_session(self, plaintext: str, owner_telegram_id: int) -> str: ...
    def decrypt_session(self, ciphertext: str, owner_telegram_id: int) -> str: ...


class SessionEncryptor:
    """AES-256-GCM encryptor bound to user ownership via AAD."""

    VERSION_PREFIX = "v1"

    def __init__(self, base64_key: str) -> None:
        if AESGCM is None:
            raise EncryptionError(
                "cryptography package is required for AES-256-GCM session encryption."
            )
        try:
            key = base64.urlsafe_b64decode(base64_key.encode("ascii"))
        except Exception as exc:
            raise EncryptionError("Invalid base64 encryption key.") from exc
        if len(key) != 32:
            raise EncryptionError("AES-256-GCM requires a 32-byte key.")
        self._aesgcm = AESGCM(key)

    @staticmethod
    def generate_key() -> str:
        """Generate a new URL-safe base64-encoded 256-bit key."""
        return base64.urlsafe_b64encode(os.urandom(32)).decode("ascii")

    @staticmethod
    def _build_aad(owner_telegram_id: int) -> bytes:
        if owner_telegram_id <= 0:
            raise EncryptionError("Invalid owner_telegram_id for AAD binding.")
        return f"tg_session:{owner_telegram_id}".encode("utf-8")

    def encrypt_session(self, plaintext: str, owner_telegram_id: int) -> str:
        """Encrypt a MTProto session string using AES-256-GCM."""
        if not plaintext:
            raise EncryptionError("Cannot encrypt an empty session string.")
        nonce = os.urandom(12)
        aad = self._build_aad(owner_telegram_id)
        ct = self._aesgcm.encrypt(nonce, plaintext.encode("utf-8"), aad)
        encoded = base64.urlsafe_b64encode(nonce + ct).decode("ascii")
        return f"{self.VERSION_PREFIX}:{encoded}"

    def decrypt_session(self, ciphertext: str, owner_telegram_id: int) -> str:
        """Decrypt and verify a MTProto session string."""
        if not ciphertext or ":" not in ciphertext:
            raise EncryptionError("Malformed encrypted session payload.")
        version, payload = ciphertext.split(":", 1)
        if version != self.VERSION_PREFIX:
            raise EncryptionError("Unsupported encryption envelope version.")
        try:
            raw = base64.urlsafe_b64decode(payload.encode("ascii"))
        except Exception as exc:
            raise EncryptionError("Corrupted encrypted session encoding.") from exc
        if len(raw) < 28:  # 12-byte nonce + 16-byte GCM tag minimum
            raise EncryptionError("Truncated encrypted session payload.")
        nonce, ct = raw[:12], raw[12:]
        aad = self._build_aad(owner_telegram_id)
        try:
            pt = self._aesgcm.decrypt(nonce, ct, aad)
        except Exception as exc:
            raise EncryptionError("Session decryption or authentication tag check failed.") from exc
        return pt.decode("utf-8")

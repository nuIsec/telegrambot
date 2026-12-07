"""Automated security tests covering config, redaction, auth portal HMAC, and throttling."""

from __future__ import annotations

import logging
import unittest

from app.config import ConfigurationError, Settings
from app.middlewares.throttling import ThrottlingError, ThrottlingMiddleware
from app.tests.test_helpers import make_test_container, make_test_settings
from app.utils.redaction import RedactingFilter, redact_text


class TestSecurityControls(unittest.IsolatedAsyncioTestCase):
    def test_settings_validation_and_non_leaking_repr(self) -> None:
        settings = make_test_settings()
        self.assertEqual(settings.bot_username, "test_mgmt_bot")
        text_repr = repr(settings)
        self.assertIn("test_mgmt_bot", text_repr)
        self.assertNotIn(settings.bot_token, text_repr)
        self.assertNotIn(settings.database_password, text_repr)
        self.assertNotIn(settings.encryption_key, text_repr)
        self.assertNotIn(settings.telegram_api_hash, text_repr)

        with self.assertRaises(ConfigurationError):
            Settings.from_env({"BOT_TOKEN": "invalid", "ADMIN_ID": "1"})

        with self.assertRaises(ConfigurationError):
            Settings.from_env({"BOT_USERNAME": "bad username!", "BOT_TOKEN": "123:abc", "ADMIN_ID": "1"})

    def test_secret_redaction_filter(self) -> None:
        raw = (
            "token=1234567:ABCDEF_SECRET_TOKEN_XYZ_1234567890 "
            "password=supersecretpass "
            "mysql+aiomysql://bot:db_secret_pw@localhost/db "
            "api_hash=0123456789abcdef0123456789abcdef"
        )
        redacted = redact_text(raw)
        self.assertNotIn("ABCDEF_SECRET_TOKEN", redacted)
        self.assertNotIn("supersecretpass", redacted)
        self.assertNotIn("db_secret_pw", redacted)
        self.assertNotIn("0123456789abcdef0123456789abcdef", redacted)

        filt = RedactingFilter(extra_secrets=("CustomSecretValue123",))
        rec = logging.LogRecord("test", logging.INFO, "", 0, "leak=%s", ("CustomSecretValue123",), None)
        filt.filter(rec)
        self.assertNotIn("CustomSecretValue123", rec.getMessage())

    async def test_auth_portal_hmac_rejects_tampering_and_cross_user_replay(self) -> None:
        services, _, _ = make_test_container()
        challenge = services.account_service.create_auth_portal_link(owner_telegram_id=1001)
        from urllib.parse import parse_qs, urlparse
        qs = parse_qs(urlparse(challenge.portal_url).query)

        # Cross-user replay attempt must fail
        with self.assertRaises(ValueError):
            await services.account_service.complete_auth_portal_callback(
                owner_telegram_id=2002,
                state=qs["state"][0],
                sig=qs["sig"][0],
                exp=int(qs["exp"][0]),
                session_string="valid_session",
            )

        # Tampered signature must fail
        with self.assertRaises(ValueError):
            await services.account_service.complete_auth_portal_callback(
                owner_telegram_id=1001,
                state=qs["state"][0],
                sig="0" * 64,
                exp=int(qs["exp"][0]),
                session_string="valid_session",
            )

    def test_throttling_and_duplicate_callback_guard(self) -> None:
        mw = ThrottlingMiddleware(requests_per_minute=3, callback_debounce_seconds=1.0)
        mw.check_rate_limit(1)
        mw.check_rate_limit(1)
        mw.check_rate_limit(1)
        with self.assertRaises(ThrottlingError):
            mw.check_rate_limit(1)

        mw.acquire_callback_guard(2, "inv:confirm_consent")
        with self.assertRaises(ThrottlingError):
            mw.acquire_callback_guard(2, "inv:confirm_consent")

"""Automated RBAC and ownership isolation tests."""

from __future__ import annotations

import unittest

from app.database.models import JobDTO, JobType
from app.handlers import admin
from app.security.permissions import AuthorizationError, require_active_user
from app.tests.test_helpers import FakeCallback, FakeMessage, FakeUser, make_test_container


class TestPermissionsAndOwnership(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.services, self.dispatcher, _ = make_test_container(admin_id=999999)
        self.admin_actor = await self.services.user_service.resolve_actor(999999, "admin", "Admin")
        self.alice = FakeUser(id=111111, username="alice", first_name="Alice")
        self.bob = FakeUser(id=222222, username="bob", first_name="Bob")
        self.alice_actor = await self.services.user_service.resolve_actor(111111, "alice", "Alice")
        self.bob_actor = await self.services.user_service.resolve_actor(222222, "bob", "Bob")

    async def test_non_admin_blocked_from_admin_command_and_callbacks(self) -> None:
        msg = FakeMessage(from_user=self.alice, text="/admin")
        with self.assertRaises(AuthorizationError):
            await admin.cmd_admin(msg, self.alice_actor, self.services)

        cb = FakeCallback(from_user=self.alice, data="adm:overview", message=msg)
        await self.dispatcher.dispatch(cb, self.alice_actor)
        self.assertTrue(cb.answers[0][1])  # show_alert=True
        self.assertIn("administrator", (cb.answers[0][0] or "").lower())

    async def test_cross_user_idor_blocked_on_jobs_and_channels(self) -> None:
        # Link Alice's account & channel
        challenge = self.services.account_service.create_auth_portal_link(111111)
        from urllib.parse import parse_qs, urlparse
        qs = parse_qs(urlparse(challenge.portal_url).query)
        await self.services.account_service.complete_auth_portal_callback(
            111111, qs["state"][0], qs["sig"][0], int(qs["exp"][0]), "alice_session"
        )
        alice_channel = await self.services.channel_service.register_and_verify_channel(self.alice_actor, "@alice_chan")
        alice_job = await self.services.repo.create_job(
            JobDTO(job_uid="alicejob1", owner_telegram_id=111111, job_type=JobType.FILE_PROCESSING)
        )

        # Bob cannot view/cancel Alice's job or select/remove Alice's channel
        with self.assertRaises(ValueError):
            await self.services.channel_service.select_channel(self.bob_actor, alice_channel.id)
        with self.assertRaises(AuthorizationError):
            await self.services.job_service.get_owned_job(self.bob_actor, alice_job.job_uid)

    async def test_blocked_user_and_maintenance_mode_enforcement(self) -> None:
        await self.services.user_service.admin_toggle_block(self.admin_actor, 222222)
        bob_refreshed = await self.services.user_service.resolve_actor(222222, "bob", "Bob")
        with self.assertRaises(AuthorizationError):
            require_active_user(bob_refreshed)

        await self.services.user_service.admin_toggle_maintenance(self.admin_actor)
        alice_refreshed = await self.services.user_service.resolve_actor(111111, "alice", "Alice")
        with self.assertRaises(AuthorizationError):
            require_active_user(alice_refreshed)

        # Admin remains permitted during maintenance
        admin_refreshed = await self.services.user_service.resolve_actor(999999, "admin", "Admin")
        require_active_user(admin_refreshed)

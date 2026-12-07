"""Automated tests for all bot command handlers."""

from __future__ import annotations

import unittest

from app.handlers import (
    account,
    admin,
    channels,
    extraction,
    file_processing,
    help as help_handlers,
    jobs,
    settings as settings_handlers,
    start,
)
from app.tests.test_helpers import FakeMessage, FakeUser, make_test_container


class TestCommandHandlers(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.services, self.dispatcher, self.mtproto = make_test_container(admin_id=999999)
        self.admin_user = FakeUser(id=999999, username="admin", first_name="Admin")
        self.regular_user = FakeUser(id=111222, username="alice", first_name="Alice")
        self.admin_actor = await self.services.user_service.resolve_actor(999999, "admin", "Admin")
        self.user_actor = await self.services.user_service.resolve_actor(111222, "alice", "Alice")

    async def test_all_primary_commands_render_real_responses(self) -> None:
        commands = [
            ("/start", start.cmd_start),
            ("/help", help_handlers.cmd_help),
            ("/account", account.cmd_account),
            ("/extract", extraction.cmd_extract),
            ("/files", file_processing.cmd_files),
            ("/channels", channels.cmd_channels),
            ("/jobs", jobs.cmd_jobs),
            ("/settings", settings_handlers.cmd_settings),
            ("/status", start.cmd_status),
            ("/cancel", start.cmd_cancel),
        ]
        for cmd_name, fn in commands:
            msg = FakeMessage(from_user=self.regular_user, text=cmd_name)
            await fn(msg, self.user_actor, self.services)
            self.assertGreaterEqual(len(msg.responses), 1, f"{cmd_name} produced no response")
            self.assertTrue(msg.responses[0][0].strip())

    async def test_admin_command_succeeds_for_admin_id(self) -> None:
        msg = FakeMessage(from_user=self.admin_user, text="/admin")
        await admin.cmd_admin(msg, self.admin_actor, self.services)
        self.assertIn("Administrator Dashboard", msg.responses[0][0])

    async def test_cancel_purges_ram_buffer_and_state(self) -> None:
        self.services.states.set(self.regular_user.id, "awaiting_upload_document")
        self.services.buffer_store.put(self.regular_user.id, [100001, 100002], "test")
        msg = FakeMessage(from_user=self.regular_user, text="/cancel")
        await start.cmd_cancel(msg, self.user_actor, self.services)
        self.assertIsNone(self.services.states.get(self.regular_user.id))
        self.assertEqual(self.services.buffer_store.count(self.regular_user.id), 0)
        self.assertIn("cancelled", msg.responses[0][0].lower())

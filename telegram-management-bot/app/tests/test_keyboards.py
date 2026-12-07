"""Automated tests verifying every registered button, keyboard, and callback handler."""

from __future__ import annotations

import unittest

from app.database.models import JobDTO, JobStatus, JobType
from app.keyboards import (
    account as kb_account,
    admin as kb_admin,
    channels as kb_channels,
    extraction as kb_extraction,
    files as kb_files,
    invitations as kb_invitations,
    jobs as kb_jobs,
    main as kb_main,
    settings as kb_settings,
)
from app.tests.test_helpers import FakeCallback, FakeMessage, FakeUser, make_test_container
from app.utils.callbacks import CALLBACK_REGISTRY, parse_callback_data


def _extract_callback_strings(markup: dict) -> list[str]:
    callbacks: list[str] = []
    for row in markup.get("inline_keyboard", []):
        for btn in row:
            if btn.get("callback_data"):
                callbacks.append(btn["callback_data"])
    return callbacks


class TestKeyboardsAndCallbacks(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.services, self.dispatcher, _ = make_test_container(admin_id=999999)
        self.admin_user = FakeUser(id=999999, username="admin", first_name="Admin")
        self.admin_actor = await self.services.user_service.resolve_actor(999999, "admin", "Admin")
        self.user_actor = await self.services.user_service.resolve_actor(111222, "alice", "Alice")

    def test_every_registry_entry_has_real_handler(self) -> None:
        self.assertEqual(set(CALLBACK_REGISTRY.keys()), set(self.dispatcher.handlers.keys()))

    def test_all_keyboard_buttons_use_registered_callbacks_within_64_bytes(self) -> None:
        markups = [
            kb_main.build_main_menu_keyboard(is_admin=True),
            kb_account.build_account_keyboard(is_connected=True, portal_url="https://auth.example.com/x"),
            kb_account.build_account_keyboard(is_connected=False),
            kb_extraction.build_extraction_keyboard(has_buffer=True, page=1, total_pages=3),
            kb_files.build_files_keyboard(has_buffer=True),
            kb_channels.build_channels_keyboard([], page=0),
            kb_invitations.build_invitations_keyboard(can_confirm=True),
            kb_jobs.build_jobs_keyboard([], page=0),
            kb_settings.build_settings_keyboard(self.services.repo._settings[111222]),  # noqa: SLF001
            kb_admin.build_admin_keyboard(maintenance_mode=False, users=[self.services.repo._users[111222]], total_users=1),  # noqa: SLF001
        ]
        for m in markups:
            for cb_str in _extract_callback_strings(m):
                self.assertLessEqual(len(cb_str.encode("utf-8")), 64)
                base_id, _ = parse_callback_data(cb_str)
                self.assertIn(base_id, CALLBACK_REGISTRY)

    async def test_all_registered_callbacks_dispatch_cleanly(self) -> None:
        # Prepare realistic prerequisite state for owner-scoped callbacks
        challenge = self.services.account_service.create_auth_portal_link(999999)
        from urllib.parse import parse_qs, urlparse
        qs = parse_qs(urlparse(challenge.portal_url).query)
        await self.services.account_service.complete_auth_portal_callback(
            999999, qs["state"][0], qs["sig"][0], int(qs["exp"][0]), "mock_session_str"
        )
        ch = await self.services.channel_service.register_and_verify_channel(self.admin_actor, "@mock_channel")
        self.services.buffer_store.put(999999, [200001, 200002], "test")
        job = await self.services.repo.create_job(
            JobDTO(job_uid="job123", owner_telegram_id=999999, job_type=JobType.INVITATION, status=JobStatus.RUNNING)
        )

        # Map parameterized callbacks to valid arguments
        sample_args = {
            "chan:select": f"chan:select:{ch.id}",
            "chan:remove": f"chan:remove:{ch.id}",
            "chan:remove_yes": f"chan:remove_yes:{ch.id}",
            "chan:page": "chan:page:0",
            "ext:page": "ext:page:0",
            "job:detail": f"job:detail:{job.job_uid}",
            "job:cancel": f"job:cancel:{job.job_uid}",
            "job:cancel_yes": f"job:cancel_yes:{job.job_uid}",
            "job:page": "job:page:0",
            "adm:user_toggle_ban": "adm:user_toggle_ban:111222",
            "adm:page": "adm:page:0",
        }

        for base_id in CALLBACK_REGISTRY:
            # Re-seed buffer before invitation/clear actions
            if base_id in {"inv:prepare", "inv:confirm_consent", "file:summary"}:
                self.services.buffer_store.put(999999, [200001, 200002], "test")
            cb_data = sample_args.get(base_id, base_id)
            msg = FakeMessage(from_user=self.admin_user)
            cb = FakeCallback(from_user=self.admin_user, data=cb_data, message=msg)
            await self.dispatcher.dispatch(cb, self.admin_actor)
            self.assertEqual(len(cb.answers), 1, f"Callback {base_id} did not answer query")

        await self.services.job_service.shutdown()

"""Automated tests for consent-based invitation jobs, FloodWait, and concurrency caps."""

from __future__ import annotations

import asyncio
import unittest

from app.database.models import InvitationOutcome, JobStatus
from app.services.job_service import JobLimitError
from app.tests.test_helpers import make_test_container


class TestJobsAndConsentedInvitations(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.services, _, self.mtproto = make_test_container(admin_id=999999)
        self.actor = await self.services.user_service.resolve_actor(333444, "carol", "Carol")

        challenge = self.services.account_service.create_auth_portal_link(333444)
        from urllib.parse import parse_qs, urlparse
        qs = parse_qs(urlparse(challenge.portal_url).query)
        await self.services.account_service.complete_auth_portal_callback(
            333444, qs["state"][0], qs["sig"][0], int(qs["exp"][0]), "carol_session"
        )
        await self.services.channel_service.register_and_verify_channel(self.actor, "@carol_channel")

    async def test_invitation_requires_explicit_consent_and_admin_permissions(self) -> None:
        self.services.buffer_store.put(333444, [100001, 100002], "In-memory .CSV")
        with self.assertRaises(ValueError):
            await self.services.invitation_service.start_consented_invitation_job(
                self.actor, consent_confirmed=False
            )

        # Remove invite rights and confirm preparation fails cleanly
        self.mtproto.channel_can_invite = False
        await self.services.channel_service.register_and_verify_channel(self.actor, "@carol_channel")
        with self.assertRaises(PermissionError):
            await self.services.invitation_service.prepare_preview(self.actor)

    async def test_consented_invitation_job_tracks_outcomes_and_purges_ram_buffer(self) -> None:
        self.mtproto.invite_outcomes = {
            100001: InvitationOutcome.INVITATION_SENT,
            100002: InvitationOutcome.ALREADY_A_MEMBER,
            100003: InvitationOutcome.PRIVACY_RESTRICTED,
        }
        self.services.buffer_store.put(333444, [100001, 100002, 100003], "In-memory .TXT")
        # Set delay to 0 in settings for fast deterministic test (service enforces min_delay_seconds=1 from test settings)
        settings = await self.services.user_service.get_settings(333444)
        settings.operation_delay_seconds = 0
        await self.services.repo.save_settings(settings)

        job = await self.services.invitation_service.start_consented_invitation_job(
            self.actor, consent_confirmed=True
        )
        # Buffer must be purged immediately after launch
        self.assertEqual(self.services.buffer_store.count(333444), 0)

        # Wait for background task to finish
        for _ in range(50):
            current = await self.services.repo.get_job(job.job_uid)
            if current and current.status in {JobStatus.COMPLETED, JobStatus.PARTIALLY_COMPLETED, JobStatus.FAILED}:
                break
            await asyncio.sleep(0.1)

        finished = await self.services.repo.get_job(job.job_uid)
        self.assertIsNotNone(finished)
        self.assertEqual(finished.status, JobStatus.PARTIALLY_COMPLETED)
        self.assertEqual(finished.summary.invitations_sent, 1)
        self.assertEqual(finished.summary.already_members, 1)
        self.assertEqual(finished.summary.privacy_restricted, 1)

    async def test_duplicate_concurrent_job_is_rejected(self) -> None:
        self.services.buffer_store.put(333444, [100001, 100002, 100003], "In-memory .TXT")
        job = await self.services.invitation_service.start_consented_invitation_job(
            self.actor, consent_confirmed=True
        )
        self.services.buffer_store.put(333444, [100004], "In-memory .TXT")
        with self.assertRaises(JobLimitError):
            await self.services.invitation_service.start_consented_invitation_job(
                self.actor, consent_confirmed=True
            )
        await self.services.job_service.cancel_job(self.actor, job.job_uid)
        await self.services.job_service.shutdown()

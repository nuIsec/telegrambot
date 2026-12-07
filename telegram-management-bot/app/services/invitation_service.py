"""Consent-Based Invitation Workflow Service.

Enforces:
- Explicit destination channel permission check (is_admin & can_invite_users)
- Explicit user consent attestation before launching
- Bounded batch limit and mandatory pacing delay
- Zero restriction bypasses, zero account rotation, zero blind retries
- Automatic in-memory ID buffer cleanup after execution/cancellation
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass

from app.database.models import AuditLogDTO, ChannelDTO, InvitationOutcome, JobDTO, JobSummaryDTO, JobType
from app.database.session import MetadataRepository
from app.security.permissions import ActorContext, require_ownership
from app.services.account_service import AccountService
from app.services.channel_service import ChannelService
from app.services.file_service import InMemoryBufferStore
from app.services.job_service import JobService
from app.services.telegram_client import MTProtoClientAdapter
from app.utils.cleanup import clear_transient_collections


@dataclass(frozen=True)
class InvitationPreview:
    channel: ChannelDTO
    eligible_count: int
    capped_batch_count: int
    delay_seconds: int
    source_label: str


class InvitationService:
    """Executes consent-based invitations or generates opt-in invite links."""

    def __init__(
        self,
        repo: MetadataRepository,
        account_service: AccountService,
        channel_service: ChannelService,
        buffer_store: InMemoryBufferStore,
        job_service: JobService,
        mtproto: MTProtoClientAdapter,
        max_batch_limit: int = 25,
        min_delay_seconds: int = 3,
    ) -> None:
        self._repo = repo
        self._account_service = account_service
        self._channel_service = channel_service
        self._buffer_store = buffer_store
        self._job_service = job_service
        self._mtproto = mtproto
        self._max_batch_limit = max_batch_limit
        self._min_delay_seconds = min_delay_seconds

    async def prepare_preview(self, actor: ActorContext) -> InvitationPreview:
        """Validate destination permissions and in-memory recipient readiness."""
        channel = await self._channel_service.get_selected_channel(actor)
        if channel is None:
            raise ValueError("Select a destination channel in Channel Management first.")
        require_ownership(actor, channel)

        if not channel.is_admin or not channel.can_invite_users:
            raise PermissionError(
                "Connected account lacks verified administrator/invite permissions on the destination channel."
            )

        buffered = self._buffer_store.get(actor.telegram_user_id)
        if buffered is None or not buffered[0]:
            raise ValueError("No eligible IDs in memory. Process a CSV/TXT file or run authorized extraction first.")

        ids, source_label = buffered
        settings = await self._repo.get_settings(actor.telegram_user_id)
        batch_cap = min(settings.batch_limit, self._max_batch_limit, len(ids))
        delay = max(settings.operation_delay_seconds, self._min_delay_seconds)
        return InvitationPreview(
            channel=channel,
            eligible_count=len(ids),
            capped_batch_count=batch_cap,
            delay_seconds=delay,
            source_label=source_label,
        )

    async def generate_opt_in_invite_link(self, actor: ActorContext) -> str:
        """Create a Telegram-supported opt-in invite link so recipients choose to join."""
        channel = await self._channel_service.get_selected_channel(actor)
        if channel is None:
            raise ValueError("Select a destination channel first.")
        require_ownership(actor, channel)
        session_str = await self._account_service.get_decrypted_session(actor.telegram_user_id)
        return await self._mtproto.create_opt_in_invite_link(session_str, channel.channel_ref)

    async def start_consented_invitation_job(
        self,
        actor: ActorContext,
        consent_confirmed: bool,
        on_complete=None,
    ) -> JobDTO:
        """Launch bounded consent-based invitation job after explicit confirmation."""
        if not consent_confirmed:
            raise ValueError("Explicit recipient consent confirmation is required before starting.")

        preview = await self.prepare_preview(actor)
        buffered = self._buffer_store.get(actor.telegram_user_id)
        assert buffered is not None
        ids, _ = buffered
        batch_ids = ids[: preview.capped_batch_count]
        channel_ref = preview.channel.channel_ref
        delay_seconds = preview.delay_seconds

        # Purge buffer immediately once copied into the ephemeral worker closure
        self._buffer_store.purge(actor.telegram_user_id)

        await self._repo.add_audit_log(
            AuditLogDTO(
                actor.telegram_user_id,
                "invitation_start",
                "confirmed",
                f"channel={channel_ref} batch={len(batch_ids)}",
            )
        )

        async def _worker(job: JobDTO, cancel_event: asyncio.Event) -> JobSummaryDTO:
            summary = JobSummaryDTO(
                total_encountered=len(batch_ids),
                valid_count=len(batch_ids),
            )
            session_str = await self._account_service.get_decrypted_session(actor.telegram_user_id)
            try:
                for idx, uid in enumerate(batch_ids, start=1):
                    if cancel_event.is_set():
                        break
                    outcome = await self._mtproto.invite_consented_user(session_str, channel_ref, uid)
                    if outcome == InvitationOutcome.INVITATION_SENT:
                        summary.invitations_sent += 1
                    elif outcome == InvitationOutcome.ALREADY_A_MEMBER:
                        summary.already_members += 1
                    elif outcome == InvitationOutcome.PRIVACY_RESTRICTED:
                        summary.privacy_restricted += 1
                    elif outcome == InvitationOutcome.PERMISSION_DENIED:
                        summary.failed_count += 1
                        job.error_summary = "Stopped: destination channel permission denied."
                        break
                    elif outcome == InvitationOutcome.FLOOD_WAIT:
                        # Respect FloodWait immediately; never rotate accounts or retry aggressively
                        summary.failed_count += 1
                        job.error_summary = "Paused/stopped: Telegram FloodWait rate limit reached."
                        break
                    else:
                        summary.failed_count += 1

                    job.progress_percent = int((idx / max(1, len(batch_ids))) * 100)
                    await self._repo.update_job(job)

                    if idx < len(batch_ids) and not cancel_event.is_set():
                        await asyncio.sleep(delay_seconds)
                return summary
            finally:
                clear_transient_collections(batch_ids)

        return await self._job_service.create_and_run_job(
            actor=actor,
            job_type=JobType.INVITATION,
            target_label=channel_ref,
            worker=_worker,
            on_complete=on_complete,
        )

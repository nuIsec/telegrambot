"""Authorized Telegram group/channel ID extraction service (RAM-only results)."""

from __future__ import annotations

from dataclasses import dataclass

from app.database.models import JobSummaryDTO
from app.security.permissions import ActorContext
from app.security.validation import validate_channel_reference, validate_telegram_user_id
from app.services.account_service import AccountService
from app.services.file_service import InMemoryBufferStore
from app.services.telegram_client import MTProtoClientAdapter
from app.utils.cleanup import clear_transient_collections


@dataclass(frozen=True)
class ExtractionStats:
    target_label: str
    total_encountered: int
    valid_ids: int
    duplicate_ids: int
    invalid_records: int
    unavailable_records: int
    partial_reason: str | None = None


class ExtractionService:
    """Extracts authorized participant IDs without bypassing privacy or storing lists."""

    def __init__(
        self,
        account_service: AccountService,
        mtproto: MTProtoClientAdapter,
        buffer_store: InMemoryBufferStore,
        max_records: int = 5000,
    ) -> None:
        self._account_service = account_service
        self._mtproto = mtproto
        self._buffer_store = buffer_store
        self._max_records = max_records

    async def extract_to_memory(
        self,
        actor: ActorContext,
        raw_group_ref: str,
        active_only: bool = False,
    ) -> ExtractionStats:
        normalized = validate_channel_reference(raw_group_ref)
        session_str = await self._account_service.get_decrypted_session(actor.telegram_user_id)
        batch = await self._mtproto.extract_authorized_participants(
            session_string=session_str,
            group_ref=normalized,
            active_only=active_only,
            limit=self._max_records,
        )

        seen: set[int] = set()
        valid_ids: list[int] = []
        duplicate_count = 0
        invalid_count = batch.invalid_count

        try:
            for raw_uid in batch.participant_ids:
                uid = validate_telegram_user_id(raw_uid)
                if uid is None:
                    invalid_count += 1
                elif uid in seen:
                    duplicate_count += 1
                else:
                    seen.add(uid)
                    valid_ids.append(uid)

            mode_label = "Active Authorized" if active_only else "Public/Authorized"
            self._buffer_store.put(actor.telegram_user_id, valid_ids, f"{mode_label}: {normalized}")

            return ExtractionStats(
                target_label=normalized,
                total_encountered=batch.total_encountered,
                valid_ids=len(valid_ids),
                duplicate_ids=duplicate_count,
                invalid_records=invalid_count,
                unavailable_records=batch.unavailable_count,
                partial_reason=batch.partial_reason,
            )
        finally:
            clear_transient_collections(seen, valid_ids)

    @staticmethod
    def to_job_summary(stats: ExtractionStats) -> JobSummaryDTO:
        return JobSummaryDTO(
            total_encountered=stats.total_encountered,
            valid_count=stats.valid_ids,
            duplicate_count=stats.duplicate_ids,
            invalid_count=stats.invalid_records,
            unavailable_count=stats.unavailable_records,
        )

"""Automated audit tests proving ZERO persistent disk or DB storage of uploaded files."""

from __future__ import annotations

import builtins
import io
import logging
import os
import tempfile
import unittest
from unittest.mock import patch

from app.handlers import file_processing
from app.middlewares.logging import configure_structured_logging
from app.tests.test_helpers import FakeMessage, FakeUser, make_test_container


class TestNoFileStorageAudit(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.services, _, _ = make_test_container()
        self.user = FakeUser(id=777111, username="uploader", first_name="Up")
        self.actor = await self.services.user_service.resolve_actor(777111, "uploader", "Up")

    async def test_file_processing_performs_zero_disk_writes_and_creates_no_uploads_dir(self) -> None:
        secret_sentinel_id = "888777666"
        csv_bytes = f"id\n{secret_sentinel_id}\n888777667\n".encode("utf-8")
        stream = io.BytesIO(csv_bytes)
        msg = FakeMessage(from_user=self.user)

        disk_writes: list[str] = []
        real_open = builtins.open

        def guarded_open(file, mode="r", *args, **kwargs):
            if any(m in mode for m in ("w", "a", "x", "+")):
                disk_writes.append(str(file))
            return real_open(file, mode, *args, **kwargs)

        with (
            patch("builtins.open", side_effect=guarded_open),
            patch("tempfile.NamedTemporaryFile", side_effect=AssertionError("Tempfile creation forbidden!")),
            patch("tempfile.mkstemp", side_effect=AssertionError("mkstemp forbidden!")),
        ):
            await file_processing.handle_document_upload(msg, self.actor, self.services, "secret_list.csv", stream)

        self.assertEqual(disk_writes, [], f"Unexpected disk writes detected: {disk_writes}")
        self.assertFalse(os.path.exists("uploads"), "uploads/ directory must never exist")
        self.assertTrue(stream.closed, "BytesIO stream must be closed after processing")

        # Verify database repository holds only aggregate job metadata, never raw file or IDs
        jobs = await self.services.repo.list_jobs(777111)
        self.assertEqual(len(jobs), 1)
        serialized_job = repr(jobs[0])
        self.assertNotIn(secret_sentinel_id, serialized_job)
        self.assertNotIn("secret_list.csv", serialized_job)

    async def test_no_file_content_leaks_into_logs(self) -> None:
        log_stream = io.StringIO()
        logger = configure_structured_logging("INFO", secrets_to_redact=())
        logger.handlers[0].stream = log_stream

        sentinel_id = "987654321"
        msg = FakeMessage(from_user=self.user)
        await file_processing.handle_document_upload(
            msg,
            self.actor,
            self.services,
            "members.txt",
            io.BytesIO(f"{sentinel_id}\n".encode("utf-8")),
        )
        logger.info("processed document for user=%s", self.user.id)
        output = log_stream.getvalue()
        self.assertNotIn(sentinel_id, output)
        self.assertNotIn("members.txt", output)

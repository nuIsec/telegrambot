"""Automated tests for strictly in-memory CSV/TXT parsing and validation."""

from __future__ import annotations

import io
import unittest

from app.security.validation import ValidationError
from app.services.file_service import InMemoryBufferStore, InMemoryFileService


class TestFileProcessing(unittest.TestCase):
    def setUp(self) -> None:
        self.store = InMemoryBufferStore()
        self.service = InMemoryFileService(self.store, max_file_size_bytes=1024 * 1024, max_records_per_file=50)

    def test_csv_header_detection_dedup_and_invalid_filtering(self) -> None:
        csv_data = (
            "username,user_id,note\n"
            "alice,100001,ok\n"
            "bob,100002,ok\n"
            "alice_dup,100001,dup\n"
            "bad_id,not_a_number,bad\n"
            ",,\n"
            "carol,100003,ok\n"
        ).encode("utf-8")
        stream = io.BytesIO(csv_data)
        summary = self.service.process_bytes_stream(42, "members.csv", stream)

        self.assertEqual(summary.file_extension, ".csv")
        self.assertEqual(summary.total_records, 5)
        self.assertEqual(summary.valid_unique_ids, 3)
        self.assertEqual(summary.duplicate_count, 1)
        self.assertEqual(summary.invalid_count, 1)
        self.assertEqual(summary.empty_lines, 1)
        self.assertTrue(stream.closed)

        buffered = self.store.get(42)
        self.assertIsNotNone(buffered)
        self.assertEqual(buffered[0], [100001, 100002, 100003])

    def test_txt_parsing_with_utf8_bom_and_commas(self) -> None:
        txt_data = "\ufeff200001\n200002, 200003\n\n200002\ninvalid\n".encode("utf-8")
        stream = io.BytesIO(txt_data)
        summary = self.service.process_bytes_stream(7, "ids.txt", stream)

        self.assertEqual(summary.file_extension, ".txt")
        self.assertEqual(summary.valid_unique_ids, 3)
        self.assertEqual(summary.duplicate_count, 1)
        self.assertEqual(summary.invalid_count, 1)
        self.assertEqual(summary.empty_lines, 1)

    def test_rejects_disallowed_extension_and_binary_magic(self) -> None:
        with self.assertRaises(ValidationError):
            self.service.process_bytes_stream(1, "evil.exe", io.BytesIO(b"100001"))
        with self.assertRaises(ValidationError):
            self.service.process_bytes_stream(1, "fake.csv", io.BytesIO(b"SQLite format 3\x00data"))
        with self.assertRaises(ValidationError):
            self.service.process_bytes_stream(1, "zipped.txt", io.BytesIO(b"PK\x03\x04payload"))

    def test_enforces_size_limit_and_record_truncation(self) -> None:
        tiny_service = InMemoryFileService(self.store, max_file_size_bytes=32, max_records_per_file=2)
        with self.assertRaises(ValidationError):
            tiny_service.process_bytes_stream(1, "big.txt", io.BytesIO(b"100001\n" * 20))

        small_service = InMemoryFileService(self.store, max_file_size_bytes=1024, max_records_per_file=2)
        summary = small_service.process_bytes_stream(9, "three.txt", io.BytesIO(b"100001\n100002\n100003\n"))
        self.assertTrue(summary.truncated)
        self.assertEqual(summary.valid_unique_ids, 2)

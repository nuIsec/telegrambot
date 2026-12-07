# No-File-Storage Compliance Audit

## 1. Guarantee Statement
This application enforces a **zero-persistent-file-storage** architecture for all user-uploaded CSV/TXT documents and extracted Telegram ID lists.

## 2. Architectural Controls Verified
1. **Direct Memory Streaming (`app/bot.py` & `app/services/file_service.py`)**:
   - Telegram documents are downloaded via `await bot.download(doc, destination=io.BytesIO())` directly into RAM.
   - No `uploads/` directory is created or referenced anywhere in application code (`uploads/` is explicitly listed in `.gitignore` as an excluded path).
   - No `tempfile.NamedTemporaryFile`, `tempfile.mkstemp`, or disk-backed `open(..., 'w')` is called during document upload, extraction, or invitation preparation.
2. **Magic-Byte & Encoding Guard (`app/security/validation.py`)**:
   - Rejects files larger than `MAX_FILE_SIZE_MB` and non-`.csv`/`.txt` extensions before decoding.
   - Blocks disguised binary files (`SQLite format 3`, `PK\x03\x04`, `\x7fELF`, `MZ`, `%PDF-`, null bytes).
3. **Ephemeral RAM Buffer (`InMemoryBufferStore`)**:
   - Holds only validated integer IDs in memory with TTL auto-eviction (`1800s`).
   - Immediately purged on `/cancel`, `nav:cancel`, `file:clear_ram`, `ext:clear_ram`, or upon launching an invitation job.
4. **Metadata-Only Database Schema (`app/database/models.py`, `001_initial_schema.sql`)**:
   - `jobs` and `job_results_summary` store only counts (`total_encountered`, `valid_count`, `duplicate_count`, `invalid_count`, `invitations_sent`, etc.) and short non-PII labels.
5. **Log Redaction (`app/utils/redaction.py`, `app/middlewares/logging.py`)**:
   - Logs record only event type and `user_id`; document contents, filenames, and extracted IDs are never written to logs.

## 3. Automated Audit Evidence
Executed via `python3 -m unittest discover -s telegram-management-bot/app/tests -t telegram-management-bot -v`:
- `test_no_file_storage.TestNoFileStorageAudit.test_file_processing_performs_zero_disk_writes_and_creates_no_uploads_dir`: **PASSED** (monkeypatched `builtins.open` write modes and `tempfile.*` to fail on any disk write; asserted `uploads/` does not exist; verified `BytesIO.closed == True`; verified `JobDTO` contains no uploaded IDs or filenames).
- `test_no_file_storage.TestNoFileStorageAudit.test_no_file_content_leaks_into_logs`: **PASSED** (captured `StructuredLoggingMiddleware` output stream and verified sentinel uploaded ID and filename are absent).
- `test_file_processing.TestFileProcessing`: **PASSED** (4 tests covering CSV headers, UTF-8 BOM TXT, binary magic rejection, size limit, and record cap).

## 4. Python Memory Cleanup Caveat
Calling `BytesIO.close()`, clearing collections (`list.clear()`, `set.clear()`), and invoking `gc.collect()` promptly drops Python references and allows heap reclamation, though CPython does not guarantee physical OS-level memory zeroing. Server restarts cleanly discard any unfinished in-memory buffers.

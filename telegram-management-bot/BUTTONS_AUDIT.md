# Inline Buttons & Callback Registry Audit

Every inline button is registered in `app/utils/callbacks.py` (`CALLBACK_REGISTRY`), bound in `app/bot.py` (`CallbackDispatcher.handlers`), and verified by:
- `test_keyboards.py::TestKeyboardsAndCallbacks::test_every_registry_entry_has_real_handler` (**PASSED**)
- `test_keyboards.py::TestKeyboardsAndCallbacks::test_all_keyboard_buttons_use_registered_callbacks_within_64_bytes` (**PASSED**)
- `test_keyboards.py::TestKeyboardsAndCallbacks::test_all_registered_callbacks_dispatch_cleanly` (**PASSED** with mocked Telegram message/callback objects)

| Button | Callback | Handler | Expected Action | Test Result |
| :--- | :--- | :--- | :--- | :--- |
| Main Menu | `nav:main` | `start.cb_main_menu` | Return to the main bot dashboard | PASSED (Mocked Unit Test) |
| Back | `nav:back` | `start.cb_back` | Navigate back to previous context | PASSED (Mocked Unit Test) |
| Cancel | `nav:cancel` | `start.cb_cancel` | Cancel active state and purge transient RAM | PASSED (Mocked Unit Test) |
| Refresh | `nav:refresh` | `start.cb_refresh` | Re-render current workspace status panel | PASSED (Mocked Unit Test) |
| Close | `nav:close` | `start.cb_close` | Dismiss current interactive message | PASSED (Mocked Unit Test) |
| Page Indicator | `nav:noop` | `start.cb_noop` | Acknowledge non-navigable page badge | PASSED (Mocked Unit Test) |
| Account Management | `menu:account` | `account.cb_menu` | Open MTProto account management panel | PASSED (Mocked Unit Test) |
| Extract IDs | `menu:extract` | `extraction.cb_menu` | Open authorized group ID extraction panel | PASSED (Mocked Unit Test) |
| Process Files | `menu:files` | `file_processing.cb_menu` | Open in-memory CSV/TXT upload instructions | PASSED (Mocked Unit Test) |
| Channel Management | `menu:channels` | `channels.cb_menu` | Open destination channel management panel | PASSED (Mocked Unit Test) |
| Invitation Management | `menu:invite` | `invitations.cb_menu` | Open consent-based invitation workflow | PASSED (Mocked Unit Test) |
| Jobs & Tasks | `menu:jobs` | `jobs.cb_menu` | Open async job monitor and history | PASSED (Mocked Unit Test) |
| Statistics | `menu:stats` | `start.cb_stats` | Show personal processing & job statistics | PASSED (Mocked Unit Test) |
| Settings | `menu:settings` | `settings.cb_menu` | Open user workspace preferences | PASSED (Mocked Unit Test) |
| Help & Documentation | `menu:help` | `help.cb_menu` | Display command & safety documentation | PASSED (Mocked Unit Test) |
| Admin Panel | `menu:admin` | `admin.cb_dashboard` | Open admin dashboard (ADMIN_ID only) | PASSED (Mocked Unit Test) |
| Connection Status | `acc:status` | `account.cb_status` | Check encrypted session & MTProto connectivity | PASSED (Mocked Unit Test) |
| Link Account | `acc:link` | `account.cb_link_start` | Generate short-lived HTTPS auth portal link | PASSED (Mocked Unit Test) |
| Reconnect | `acc:reconnect` | `account.cb_reconnect` | Re-validate stored encrypted MTProto session | PASSED (Mocked Unit Test) |
| Disconnect | `acc:disconnect` | `account.cb_disconnect_confirm` | Prompt confirmation to wipe session | PASSED (Mocked Unit Test) |
| Confirm Disconnect | `acc:disconnect_yes` | `account.cb_disconnect_execute` | Wipe encrypted session token | PASSED (Mocked Unit Test) |
| Auth Errors | `acc:errors` | `account.cb_errors` | View recent connection error summary | PASSED (Mocked Unit Test) |
| Start Extraction | `ext:start` | `extraction.cb_prompt_target` | Prompt for authorized group/channel reference | PASSED (Mocked Unit Test) |
| Public / Eligible | `ext:mode_public` | `extraction.cb_mode_public` | Select authorized participant extraction | PASSED (Mocked Unit Test) |
| Recently Active | `ext:mode_active` | `extraction.cb_mode_active` | Extract visible recently active members | PASSED (Mocked Unit Test) |
| Extraction Pagination | `ext:page` | `extraction.cb_paginate` | Browse extraction summary pages | PASSED (Mocked Unit Test) |
| Clear Memory Buffer | `ext:clear_ram` | `extraction.cb_clear_ram` | Purge transient extracted IDs from RAM | PASSED (Mocked Unit Test) |
| Upload CSV / TXT | `file:upload_prompt` | `file_processing.cb_prompt_upload` | Enter waiting state for RAM document stream | PASSED (Mocked Unit Test) |
| Memory Summary | `file:summary` | `file_processing.cb_summary` | Show current in-memory deduplicated count | PASSED (Mocked Unit Test) |
| Purge RAM Buffer | `file:clear_ram` | `file_processing.cb_clear_ram` | Release uploaded bytes and IDs from memory | PASSED (Mocked Unit Test) |
| Eligible Channels | `chan:list` | `channels.cb_list` | List user-registered destination channels | PASSED (Mocked Unit Test) |
| Add / Verify Channel | `chan:add` | `channels.cb_add_prompt` | Prompt for channel @username or -100 ID | PASSED (Mocked Unit Test) |
| Re-Verify Rights | `chan:verify` | `channels.cb_verify` | Check invite & admin privileges via MTProto | PASSED (Mocked Unit Test) |
| Set Destination | `chan:select` | `channels.cb_select` | Select channel as active destination | PASSED (Mocked Unit Test) |
| Remove Channel | `chan:remove` | `channels.cb_remove_confirm` | Confirm removal of saved channel metadata | PASSED (Mocked Unit Test) |
| Confirm Remove | `chan:remove_yes` | `channels.cb_remove_execute` | Delete owned channel metadata record | PASSED (Mocked Unit Test) |
| Channel Pagination | `chan:page` | `channels.cb_paginate` | Paginate saved channels list | PASSED (Mocked Unit Test) |
| Prepare Consent Batch | `inv:prepare` | `invitations.cb_prepare` | Preview destination, count, and compliance rules | PASSED (Mocked Unit Test) |
| Confirm Consent & Start | `inv:confirm_consent` | `invitations.cb_confirm_execute` | Launch bounded consent-based job | PASSED (Mocked Unit Test) |
| Generate Invite Link | `inv:generate_link` | `invitations.cb_invite_link` | Create official Telegram opt-in invite link | PASSED (Mocked Unit Test) |
| Cancel Invitation | `inv:cancel_flow` | `invitations.cb_cancel` | Abort invitation setup and clear RAM buffer | PASSED (Mocked Unit Test) |
| Active Jobs | `job:active` | `jobs.cb_filter_active` | Show running and waiting jobs | PASSED (Mocked Unit Test) |
| Completed Jobs | `job:completed` | `jobs.cb_filter_completed` | Show completed & partially completed jobs | PASSED (Mocked Unit Test) |
| Failed / Cancelled | `job:failed` | `jobs.cb_filter_failed` | Show failed and cancelled jobs | PASSED (Mocked Unit Test) |
| Job Details | `job:detail` | `jobs.cb_detail` | Inspect aggregate summary for owned job | PASSED (Mocked Unit Test) |
| Cancel Job | `job:cancel` | `jobs.cb_cancel_confirm` | Prompt confirmation to cancel running job | PASSED (Mocked Unit Test) |
| Confirm Cancel Job | `job:cancel_yes` | `jobs.cb_cancel_execute` | Cancel owned job and release RAM state | PASSED (Mocked Unit Test) |
| Job Pagination | `job:page` | `jobs.cb_paginate` | Paginate user job list | PASSED (Mocked Unit Test) |
| Operation Delay | `set:delay` | `settings.cb_cycle_delay` | Adjust safe delay between API calls | PASSED (Mocked Unit Test) |
| Batch Limit | `set:batch` | `settings.cb_cycle_batch` | Adjust per-job recipient limit within cap | PASSED (Mocked Unit Test) |
| Notifications | `set:notify` | `settings.cb_toggle_notifications` | Toggle job completion alerts | PASSED (Mocked Unit Test) |
| Strict Deduplication | `set:dedup` | `settings.cb_toggle_dedup` | Toggle strict duplicate filtering | PASSED (Mocked Unit Test) |
| System Overview | `adm:overview` | `admin.cb_dashboard` | Show aggregate users, jobs, DB status (ADMIN_ID) | PASSED (Mocked Unit Test) |
| User Management | `adm:users` | `admin.cb_users` | List users with block/unblock controls (ADMIN_ID) | PASSED (Mocked Unit Test) |
| Block / Unblock User | `adm:user_toggle_ban` | `admin.cb_toggle_ban` | Toggle user suspension (ADMIN_ID) | PASSED (Mocked Unit Test) |
| Job Monitor | `adm:jobs` | `admin.cb_jobs` | Monitor global jobs (ADMIN_ID) | PASSED (Mocked Unit Test) |
| Health & Errors | `adm:health` | `admin.cb_health` | Check DB ping and worker counts (ADMIN_ID) | PASSED (Mocked Unit Test) |
| Maintenance Mode | `adm:maintenance` | `admin.cb_toggle_maintenance` | Toggle maintenance mode (ADMIN_ID) | PASSED (Mocked Unit Test) |
| Audit Logs | `adm:audit` | `admin.cb_audit_logs` | View redacted security audit logs (ADMIN_ID) | PASSED (Mocked Unit Test) |
| App Settings | `adm:settings` | `admin.cb_app_settings` | Inspect runtime caps & version (ADMIN_ID) | PASSED (Mocked Unit Test) |
| Admin Pagination | `adm:page` | `admin.cb_paginate` | Paginate admin user lists (ADMIN_ID) | PASSED (Mocked Unit Test) |

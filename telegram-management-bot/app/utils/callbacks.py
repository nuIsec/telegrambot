"""Central Callback & Button Registry.

Every inline keyboard button in the application MUST be registered here with:
- a unique callback prefix/identifier
- an explicit handler reference
- an authorization level ('user', 'admin', 'owner')
- a clear description of its expected action
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

AuthScope = Literal["user", "admin", "owner"]


@dataclass(frozen=True)
class CallbackSpec:
    """Metadata specification for a registered callback button."""

    callback_id: str
    label: str
    handler: str
    expected_action: str
    auth_scope: AuthScope = "user"
    requires_confirmation: bool = False


CALLBACK_REGISTRY: dict[str, CallbackSpec] = {
    # Navigation & Common
    "nav:main": CallbackSpec("nav:main", "Main Menu", "start.cb_main_menu", "Return to the main bot dashboard"),
    "nav:back": CallbackSpec("nav:back", "Back", "start.cb_back", "Navigate back to previous context"),
    "nav:cancel": CallbackSpec("nav:cancel", "Cancel", "start.cb_cancel", "Cancel active state/wizard and clear transient RAM"),
    "nav:refresh": CallbackSpec("nav:refresh", "Refresh", "start.cb_refresh", "Re-render current status panel"),
    "nav:close": CallbackSpec("nav:close", "Close", "start.cb_close", "Dismiss current interactive message"),
    "nav:noop": CallbackSpec("nav:noop", "Page Indicator", "start.cb_noop", "Acknowledge non-navigable pagination indicator"),

    # Main Menu Sections
    "menu:account": CallbackSpec("menu:account", "Account Management", "account.cb_menu", "Open MTProto account management panel"),
    "menu:extract": CallbackSpec("menu:extract", "Extract IDs", "extraction.cb_menu", "Open authorized group ID extraction panel"),
    "menu:files": CallbackSpec("menu:files", "Process Files", "file_processing.cb_menu", "Open in-memory CSV/TXT upload instructions"),
    "menu:channels": CallbackSpec("menu:channels", "Channel Management", "channels.cb_menu", "Open destination channel management panel"),
    "menu:invite": CallbackSpec("menu:invite", "Invitation Management", "invitations.cb_menu", "Open consent-based invitation workflow"),
    "menu:jobs": CallbackSpec("menu:jobs", "Jobs & Tasks", "jobs.cb_menu", "Open async job monitor and history"),
    "menu:stats": CallbackSpec("menu:stats", "Statistics", "start.cb_stats", "Show personal processing & job statistics"),
    "menu:settings": CallbackSpec("menu:settings", "Settings", "settings.cb_menu", "Open user workspace preferences"),
    "menu:help": CallbackSpec("menu:help", "Help & Documentation", "help.cb_menu", "Display command & safety documentation"),
    "menu:admin": CallbackSpec("menu:admin", "Admin Panel", "admin.cb_dashboard", "Open admin dashboard (ADMIN_ID only)", auth_scope="admin"),

    # Account Management
    "acc:status": CallbackSpec("acc:status", "Connection Status", "account.cb_status", "Check encrypted session & MTProto connectivity"),
    "acc:link": CallbackSpec("acc:link", "Link Account", "account.cb_link_start", "Generate short-lived HTTPS auth portal link"),
    "acc:reconnect": CallbackSpec("acc:reconnect", "Reconnect", "account.cb_reconnect", "Re-validate stored encrypted MTProto session"),
    "acc:disconnect": CallbackSpec("acc:disconnect", "Disconnect", "account.cb_disconnect_confirm", "Prompt confirmation to revoke & delete session", requires_confirmation=True),
    "acc:disconnect_yes": CallbackSpec("acc:disconnect_yes", "Confirm Disconnect", "account.cb_disconnect_execute", "Revoke session and wipe encrypted token", auth_scope="owner"),
    "acc:errors": CallbackSpec("acc:errors", "Auth Errors", "account.cb_errors", "View recent account connection error summary"),

    # Extraction
    "ext:start": CallbackSpec("ext:start", "Start Extraction", "extraction.cb_prompt_target", "Prompt for authorized group/channel reference"),
    "ext:mode_public": CallbackSpec("ext:mode_public", "Public Info & Eligible Members", "extraction.cb_mode_public", "Select authorized participant extraction"),
    "ext:mode_active": CallbackSpec("ext:mode_active", "Recently Active (Authorized)", "extraction.cb_mode_active", "Extract only visible recently active members"),
    "ext:page": CallbackSpec("ext:page", "Paginate Extraction", "extraction.cb_paginate", "Browse in-memory extraction summary pages"),
    "ext:clear_ram": CallbackSpec("ext:clear_ram", "Clear Memory Buffer", "extraction.cb_clear_ram", "Purge transient extracted IDs from RAM"),

    # File Processing (Strict No-Storage)
    "file:upload_prompt": CallbackSpec("file:upload_prompt", "Upload CSV/TXT", "file_processing.cb_prompt_upload", "Enter waiting state for in-memory document stream"),
    "file:summary": CallbackSpec("file:summary", "Memory Summary", "file_processing.cb_summary", "Show current in-memory deduplicated count"),
    "file:clear_ram": CallbackSpec("file:clear_ram", "Purge RAM Buffer", "file_processing.cb_clear_ram", "Release uploaded document bytes and IDs from memory"),

    # Channel Management
    "chan:list": CallbackSpec("chan:list", "Eligible Channels", "channels.cb_list", "List user's registered destination channels"),
    "chan:add": CallbackSpec("chan:add", "Select / Add Channel", "channels.cb_add_prompt", "Prompt for channel @username or -100 ID"),
    "chan:verify": CallbackSpec("chan:verify", "Verify Admin Rights", "channels.cb_verify", "Check invite & admin privileges via MTProto"),
    "chan:select": CallbackSpec("chan:select", "Set Destination", "channels.cb_select", "Select channel as active invitation destination", auth_scope="owner"),
    "chan:remove": CallbackSpec("chan:remove", "Remove Channel", "channels.cb_remove_confirm", "Confirm removal of saved channel metadata", auth_scope="owner", requires_confirmation=True),
    "chan:remove_yes": CallbackSpec("chan:remove_yes", "Confirm Remove", "channels.cb_remove_execute", "Delete channel metadata record", auth_scope="owner"),
    "chan:page": CallbackSpec("chan:page", "Channel Pagination", "channels.cb_paginate", "Paginate saved channels list"),

    # Consent-Based Invitations
    "inv:prepare": CallbackSpec("inv:prepare", "Prepare Consent Batch", "invitations.cb_prepare", "Preview destination channel, eligible count, and invite link fallback"),
    "inv:confirm_consent": CallbackSpec("inv:confirm_consent", "Confirm Consent & Start", "invitations.cb_confirm_execute", "Verify explicit consent attestation and launch bounded job", requires_confirmation=True),
    "inv:generate_link": CallbackSpec("inv:generate_link", "Generate Invite Link", "invitations.cb_invite_link", "Provide official Telegram opt-in invite link"),
    "inv:cancel_flow": CallbackSpec("inv:cancel_flow", "Cancel Invitation", "invitations.cb_cancel", "Abort invitation setup and clear RAM buffer"),

    # Jobs & Tasks
    "job:active": CallbackSpec("job:active", "Active Jobs", "jobs.cb_filter_active", "Show running and waiting jobs"),
    "job:completed": CallbackSpec("job:completed", "Completed Jobs", "jobs.cb_filter_completed", "Show completed & partially completed jobs"),
    "job:failed": CallbackSpec("job:failed", "Failed / Cancelled", "jobs.cb_filter_failed", "Show failed and cancelled jobs"),
    "job:detail": CallbackSpec("job:detail", "Job Details", "jobs.cb_detail", "Inspect aggregate summary for owned job", auth_scope="owner"),
    "job:cancel": CallbackSpec("job:cancel", "Cancel Job", "jobs.cb_cancel_confirm", "Prompt confirmation to cancel running job", auth_scope="owner", requires_confirmation=True),
    "job:cancel_yes": CallbackSpec("job:cancel_yes", "Confirm Cancel Job", "jobs.cb_cancel_execute", "Cancel owned job and release RAM state", auth_scope="owner"),
    "job:page": CallbackSpec("job:page", "Job Pagination", "jobs.cb_paginate", "Paginate user job list"),

    # User Settings
    "set:delay": CallbackSpec("set:delay", "Operation Delay", "settings.cb_cycle_delay", "Adjust safe delay between Telegram API calls"),
    "set:batch": CallbackSpec("set:batch", "Batch Limit", "settings.cb_cycle_batch", "Adjust per-job recipient limit within cap"),
    "set:notify": CallbackSpec("set:notify", "Notifications", "settings.cb_toggle_notifications", "Toggle job completion notifications"),
    "set:dedup": CallbackSpec("set:dedup", "Strict Deduplication", "settings.cb_toggle_dedup", "Toggle strict cross-batch duplicate filtering"),

    # Admin Panel (ADMIN_ID guarded)
    "adm:overview": CallbackSpec("adm:overview", "System Overview", "admin.cb_dashboard", "Show system, DB, and user aggregate stats", auth_scope="admin"),
    "adm:users": CallbackSpec("adm:users", "User Management", "admin.cb_users", "List registered users with block/unblock controls", auth_scope="admin"),
    "adm:user_toggle_ban": CallbackSpec("adm:user_toggle_ban", "Block / Unblock User", "admin.cb_toggle_ban", "Toggle user suspension status", auth_scope="admin"),
    "adm:jobs": CallbackSpec("adm:jobs", "Job Monitor", "admin.cb_jobs", "Monitor active and failed jobs across workspace", auth_scope="admin"),
    "adm:health": CallbackSpec("adm:health", "Health & Errors", "admin.cb_health", "Check DB latency, Telegram status, and error counts", auth_scope="admin"),
    "adm:maintenance": CallbackSpec("adm:maintenance", "Maintenance Mode", "admin.cb_toggle_maintenance", "Toggle global maintenance mode", auth_scope="admin"),
    "adm:audit": CallbackSpec("adm:audit", "Audit Logs", "admin.cb_audit_logs", "View recent redacted security audit logs", auth_scope="admin"),
    "adm:settings": CallbackSpec("adm:settings", "App Settings", "admin.cb_app_settings", "Inspect runtime limits & version info", auth_scope="admin"),
    "adm:page": CallbackSpec("adm:page", "Admin Pagination", "admin.cb_paginate", "Paginate admin user or audit lists", auth_scope="admin"),
}


def parse_callback_data(raw_data: str) -> tuple[str, list[str]]:
    """Parse callback_data of form 'scope:action' or 'scope:action:arg1:arg2'."""
    if not raw_data or len(raw_data) > 64:
        raise ValueError("Invalid callback payload length.")
    parts = raw_data.split(":")
    if len(parts) < 2:
        raise ValueError("Malformed callback identifier.")
    base_id = f"{parts[0]}:{parts[1]}"
    if base_id not in CALLBACK_REGISTRY:
        raise ValueError(f"Unregistered callback identifier: {base_id}")
    return base_id, parts[2:]


def build_callback_data(base_id: str, *args: str | int) -> str:
    """Build and validate a Telegram-compliant <= 64-byte callback string."""
    if base_id not in CALLBACK_REGISTRY:
        raise ValueError(f"Cannot build unregistered callback: {base_id}")
    if not args:
        return base_id
    encoded = f"{base_id}:" + ":".join(str(a) for a in args)
    if len(encoded.encode("utf-8")) > 64:
        raise ValueError(f"Callback payload exceeds Telegram 64-byte limit: {encoded}")
    return encoded

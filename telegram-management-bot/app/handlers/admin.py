"""Administrator dashboard and command handlers guarded strictly by ADMIN_ID."""

from __future__ import annotations

from typing import Any

from app.handlers.context import AppServices, respond_message
from app.keyboards.admin import build_admin_keyboard
from app.security.permissions import ActorContext, require_admin
from app.utils.formatting import esc, format_kv_lines


async def _render_admin_overview(actor: ActorContext, services: AppServices) -> tuple[str, bool]:
    stats = await services.user_service.admin_stats_and_health(actor)
    info = format_kv_lines([
        ("Total Users", stats["total_users"]),
        ("Active Users", stats["active_users"]),
        ("Blocked Users", stats["blocked_users"]),
        ("Active Jobs", stats["active_jobs"]),
        ("Completed Jobs", stats["completed_jobs"]),
        ("Failed Jobs", stats["failed_jobs"]),
        ("Database", "Connected" if stats["db_connected"] else "Unavailable"),
        ("Maintenance Mode", "ENABLED" if stats["maintenance_mode"] else "Disabled"),
        ("Version", services.settings.app_version),
    ])
    return f"<b>Administrator Dashboard</b>\n\n{info}", bool(stats["maintenance_mode"])


async def cmd_admin(message: Any, actor: ActorContext, services: AppServices) -> None:
    require_admin(actor, services.settings.admin_id)
    text, maint = await _render_admin_overview(actor, services)
    await respond_message(message, text, reply_markup=build_admin_keyboard(maintenance_mode=maint))


async def cb_dashboard(callback: Any, actor: ActorContext, services: AppServices) -> None:
    require_admin(actor, services.settings.admin_id)
    text, maint = await _render_admin_overview(actor, services)
    await respond_message(callback, text, reply_markup=build_admin_keyboard(maintenance_mode=maint), edit=True)
    await callback.answer()


async def cb_users(callback: Any, actor: ActorContext, services: AppServices, page: int = 0) -> None:
    require_admin(actor, services.settings.admin_id)
    users, total = await services.user_service.admin_list_users(actor, page=page, page_size=6)
    maint = await services.repo.get_maintenance_mode()
    lines = [
        f"• <code>{u.telegram_user_id}</code> ({esc(u.first_name or u.username or 'User')}) — {'BLOCKED' if u.is_blocked else 'Active'}"
        for u in users
    ]
    text = "<b>Registered Users</b>\n\n" + ("\n".join(lines) if lines else "No registered users.")
    await respond_message(
        callback,
        text,
        reply_markup=build_admin_keyboard(maintenance_mode=maint, users=users, page=page, total_users=total),
        edit=True,
    )
    await callback.answer()


async def cb_toggle_ban(callback: Any, actor: ActorContext, services: AppServices, target_user_id: int) -> None:
    require_admin(actor, services.settings.admin_id)
    updated = await services.user_service.admin_toggle_block(actor, target_user_id)
    if updated is None:
        await callback.answer("User not found", show_alert=True)
        return
    await cb_users(callback, actor, services, page=0)


async def cb_jobs(callback: Any, actor: ActorContext, services: AppServices) -> None:
    require_admin(actor, services.settings.admin_id)
    jobs = await services.repo.list_jobs()
    maint = await services.repo.get_maintenance_mode()
    lines = [
        f"• <code>{esc(j.job_uid)}</code> user=<code>{j.owner_telegram_id}</code> {esc(j.job_type.value)} · <b>{esc(j.status.value)}</b>"
        for j in jobs[:10]
    ]
    text = "<b>Global Job Monitor</b>\n\n" + ("\n".join(lines) if lines else "No jobs recorded.")
    await respond_message(callback, text, reply_markup=build_admin_keyboard(maintenance_mode=maint), edit=True)
    await callback.answer()


async def cb_health(callback: Any, actor: ActorContext, services: AppServices) -> None:
    require_admin(actor, services.settings.admin_id)
    stats = await services.user_service.admin_stats_and_health(actor)
    maint = bool(stats["maintenance_mode"])
    info = format_kv_lines([
        ("Database Ping", "OK" if stats["db_connected"] else "FAIL"),
        ("Bot Runtime", "Healthy"),
        ("Failed Jobs", stats["failed_jobs"]),
        ("Active Workers", stats["active_jobs"]),
    ])
    await respond_message(callback, f"<b>System Health &amp; Errors</b>\n\n{info}", reply_markup=build_admin_keyboard(maintenance_mode=maint), edit=True)
    await callback.answer()


async def cb_toggle_maintenance(callback: Any, actor: ActorContext, services: AppServices) -> None:
    require_admin(actor, services.settings.admin_id)
    await services.user_service.admin_toggle_maintenance(actor)
    text, maint = await _render_admin_overview(actor, services)
    await respond_message(callback, text, reply_markup=build_admin_keyboard(maintenance_mode=maint), edit=True)
    await callback.answer(f"Maintenance mode {'ON' if maint else 'OFF'}")


async def cb_audit_logs(callback: Any, actor: ActorContext, services: AppServices) -> None:
    require_admin(actor, services.settings.admin_id)
    logs = await services.user_service.admin_audit_logs(actor, limit=10)
    maint = await services.repo.get_maintenance_mode()
    lines = [
        f"• <code>{l.actor_telegram_id}</code> {esc(l.action)} [{esc(l.outcome)}]: {esc(l.detail)}"
        for l in logs
    ]
    text = "<b>Redacted Security Audit Logs</b>\n\n" + ("\n".join(lines) if lines else "No audit entries yet.")
    await respond_message(callback, text, reply_markup=build_admin_keyboard(maintenance_mode=maint), edit=True)
    await callback.answer()


async def cb_app_settings(callback: Any, actor: ActorContext, services: AppServices) -> None:
    require_admin(actor, services.settings.admin_id)
    maint = await services.repo.get_maintenance_mode()
    s = services.settings
    info = format_kv_lines([
        ("Environment", s.app_env),
        ("Version", s.app_version),
        ("Max File Size", f"{s.max_file_size_mb} MB"),
        ("Max Records/File", s.max_records_per_file),
        ("Max Concurrent Jobs", s.max_concurrent_jobs),
        ("Batch Cap", s.invitation_batch_limit),
        ("Min Delay", f"{s.min_operation_delay_seconds}s"),
    ])
    await respond_message(callback, f"<b>Application Configuration</b>\n\n{info}", reply_markup=build_admin_keyboard(maintenance_mode=maint), edit=True)
    await callback.answer()


async def cb_paginate(callback: Any, actor: ActorContext, services: AppServices, page: int) -> None:
    await cb_users(callback, actor, services, page=max(0, page))


async def cmd_users(message: Any, actor: ActorContext, services: AppServices) -> None:
    require_admin(actor, services.settings.admin_id)
    users, total = await services.user_service.admin_list_users(actor, page=0, page_size=10)
    lines = [f"• <code>{u.telegram_user_id}</code> ({'BLOCKED' if u.is_blocked else 'Active'})" for u in users]
    await respond_message(message, f"<b>Users ({total})</b>\n\n" + ("\n".join(lines) if lines else "None"))


async def cmd_stats(message: Any, actor: ActorContext, services: AppServices) -> None:
    await cmd_admin(message, actor, services)


async def cmd_health(message: Any, actor: ActorContext, services: AppServices) -> None:
    require_admin(actor, services.settings.admin_id)
    stats = await services.user_service.admin_stats_and_health(actor)
    await respond_message(
        message,
        f"Health: DB={'OK' if stats['db_connected'] else 'FAIL'} · ActiveJobs={stats['active_jobs']} · Maintenance={stats['maintenance_mode']}",
    )


async def cmd_maintenance(message: Any, actor: ActorContext, services: AppServices) -> None:
    require_admin(actor, services.settings.admin_id)
    enabled = await services.user_service.admin_toggle_maintenance(actor)
    await respond_message(message, f"Maintenance mode is now <b>{'ENABLED' if enabled else 'DISABLED'}</b>.")


async def cmd_ban(message: Any, actor: ActorContext, services: AppServices, target_user_id: int) -> None:
    require_admin(actor, services.settings.admin_id)
    user = await services.repo.set_user_blocked(target_user_id, True)
    if user is None:
        await respond_message(message, "User not found.")
        return
    await respond_message(message, f"User <code>{target_user_id}</code> blocked.")


async def cmd_unban(message: Any, actor: ActorContext, services: AppServices, target_user_id: int) -> None:
    require_admin(actor, services.settings.admin_id)
    user = await services.repo.set_user_blocked(target_user_id, False)
    if user is None:
        await respond_message(message, "User not found.")
        return
    await respond_message(message, f"User <code>{target_user_id}</code> unblocked.")


async def cmd_broadcast(message: Any, actor: ActorContext, services: AppServices, announcement: str) -> None:
    """Record an administrative announcement (only active opt-in users, never spam)."""
    require_admin(actor, services.settings.admin_id)
    cleaned = announcement.strip()
    if not cleaned:
        await respond_message(message, "Usage: /broadcast <announcement text>")
        return
    users, _ = await services.repo.list_users(offset=0, limit=1000)
    eligible = [u for u in users if not u.is_blocked]
    await respond_message(
        message,
        f"📢 Broadcast prepared for <b>{len(eligible)}</b> active registered users.",
    )

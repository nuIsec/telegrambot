"""Bot router, central callback dispatcher, and aiogram 3.x integration."""

from __future__ import annotations

import io
from typing import Any, Awaitable, Callable

from app.config import Settings
from app.database.session import InMemoryMetadataRepository, MetadataRepository
from app.handlers import (
    account,
    admin,
    channels,
    extraction,
    file_processing,
    help as help_handlers,
    invitations,
    jobs,
    settings as settings_handlers,
    start,
)
from app.handlers.context import AppServices
from app.middlewares.authorization import AuthorizationMiddleware
from app.middlewares.logging import StructuredLoggingMiddleware, configure_structured_logging
from app.middlewares.throttling import ThrottlingError, ThrottlingMiddleware
from app.security.encryption import AEADProvider, SessionEncryptor
from app.security.permissions import ActorContext, AuthorizationError, require_admin
from app.services.account_service import AccountService
from app.services.channel_service import ChannelService
from app.services.extraction_service import ExtractionService
from app.services.file_service import InMemoryBufferStore, InMemoryFileService
from app.services.invitation_service import InvitationService
from app.services.job_service import JobService
from app.services.telegram_client import MTProtoClientAdapter, TelethonMTProtoAdapter
from app.services.user_service import UserService
from app.utils.callbacks import CALLBACK_REGISTRY, parse_callback_data

try:
    from aiogram import Bot, Dispatcher, F, Router
    from aiogram.filters import Command
    from aiogram.types import BotCommand, CallbackQuery, Message
    AIOGRAM_AVAILABLE = True
except ImportError:  # pragma: no cover
    AIOGRAM_AVAILABLE = False

CallbackFn = Callable[[Any, ActorContext, AppServices, list[str]], Awaitable[None]]


async def _no_args(fn: Callable[[Any, ActorContext, AppServices], Awaitable[None]], cb: Any, actor: ActorContext, services: AppServices, args: list[str]) -> None:
    await fn(cb, actor, services)


class CallbackDispatcher:
    """Centralized dispatcher mapping every CALLBACK_REGISTRY ID to its handler."""

    def __init__(self, services: AppServices) -> None:
        self._services = services
        self.handlers: dict[str, CallbackFn] = {
            "nav:main": lambda cb, a, s, _: start.cb_main_menu(cb, a, s),
            "nav:back": lambda cb, a, s, _: start.cb_back(cb, a, s),
            "nav:cancel": lambda cb, a, s, _: start.cb_cancel(cb, a, s),
            "nav:refresh": lambda cb, a, s, _: start.cb_refresh(cb, a, s),
            "nav:close": lambda cb, a, s, _: start.cb_close(cb, a, s),
            "nav:noop": lambda cb, a, s, _: start.cb_noop(cb, a, s),

            "menu:account": lambda cb, a, s, _: account.cb_menu(cb, a, s),
            "menu:extract": lambda cb, a, s, _: extraction.cb_menu(cb, a, s),
            "menu:files": lambda cb, a, s, _: file_processing.cb_menu(cb, a, s),
            "menu:channels": lambda cb, a, s, _: channels.cb_menu(cb, a, s),
            "menu:invite": lambda cb, a, s, _: invitations.cb_menu(cb, a, s),
            "menu:jobs": lambda cb, a, s, _: jobs.cb_menu(cb, a, s),
            "menu:stats": lambda cb, a, s, _: start.cb_stats(cb, a, s),
            "menu:settings": lambda cb, a, s, _: settings_handlers.cb_menu(cb, a, s),
            "menu:help": lambda cb, a, s, _: help_handlers.cb_menu(cb, a, s),
            "menu:admin": lambda cb, a, s, _: admin.cb_dashboard(cb, a, s),

            "acc:status": lambda cb, a, s, _: account.cb_status(cb, a, s),
            "acc:link": lambda cb, a, s, _: account.cb_link_start(cb, a, s),
            "acc:reconnect": lambda cb, a, s, _: account.cb_reconnect(cb, a, s),
            "acc:disconnect": lambda cb, a, s, _: account.cb_disconnect_confirm(cb, a, s),
            "acc:disconnect_yes": lambda cb, a, s, _: account.cb_disconnect_execute(cb, a, s),
            "acc:errors": lambda cb, a, s, _: account.cb_errors(cb, a, s),

            "ext:start": lambda cb, a, s, _: extraction.cb_prompt_target(cb, a, s),
            "ext:mode_public": lambda cb, a, s, _: extraction.cb_mode_public(cb, a, s),
            "ext:mode_active": lambda cb, a, s, _: extraction.cb_mode_active(cb, a, s),
            "ext:page": lambda cb, a, s, args: extraction.cb_paginate(cb, a, s, int(args[0]) if args else 0),
            "ext:clear_ram": lambda cb, a, s, _: extraction.cb_clear_ram(cb, a, s),

            "file:upload_prompt": lambda cb, a, s, _: file_processing.cb_prompt_upload(cb, a, s),
            "file:summary": lambda cb, a, s, _: file_processing.cb_summary(cb, a, s),
            "file:clear_ram": lambda cb, a, s, _: file_processing.cb_clear_ram(cb, a, s),

            "chan:list": lambda cb, a, s, _: channels.cb_list(cb, a, s),
            "chan:add": lambda cb, a, s, _: channels.cb_add_prompt(cb, a, s),
            "chan:verify": lambda cb, a, s, _: channels.cb_verify(cb, a, s),
            "chan:select": lambda cb, a, s, args: channels.cb_select(cb, a, s, int(args[0])),
            "chan:remove": lambda cb, a, s, args: channels.cb_remove_confirm(cb, a, s, int(args[0])),
            "chan:remove_yes": lambda cb, a, s, args: channels.cb_remove_execute(cb, a, s, int(args[0])),
            "chan:page": lambda cb, a, s, args: channels.cb_paginate(cb, a, s, int(args[0]) if args else 0),

            "inv:prepare": lambda cb, a, s, _: invitations.cb_prepare(cb, a, s),
            "inv:confirm_consent": lambda cb, a, s, _: invitations.cb_confirm_execute(cb, a, s),
            "inv:generate_link": lambda cb, a, s, _: invitations.cb_invite_link(cb, a, s),
            "inv:cancel_flow": lambda cb, a, s, _: invitations.cb_cancel(cb, a, s),

            "job:active": lambda cb, a, s, _: jobs.cb_filter_active(cb, a, s),
            "job:completed": lambda cb, a, s, _: jobs.cb_filter_completed(cb, a, s),
            "job:failed": lambda cb, a, s, _: jobs.cb_filter_failed(cb, a, s),
            "job:detail": lambda cb, a, s, args: jobs.cb_detail(cb, a, s, args[0]),
            "job:cancel": lambda cb, a, s, args: jobs.cb_cancel_confirm(cb, a, s, args[0]),
            "job:cancel_yes": lambda cb, a, s, args: jobs.cb_cancel_execute(cb, a, s, args[0]),
            "job:page": lambda cb, a, s, args: jobs.cb_paginate(cb, a, s, int(args[0]) if args else 0),

            "set:delay": lambda cb, a, s, _: settings_handlers.cb_cycle_delay(cb, a, s),
            "set:batch": lambda cb, a, s, _: settings_handlers.cb_cycle_batch(cb, a, s),
            "set:notify": lambda cb, a, s, _: settings_handlers.cb_toggle_notifications(cb, a, s),
            "set:dedup": lambda cb, a, s, _: settings_handlers.cb_toggle_dedup(cb, a, s),

            "adm:overview": lambda cb, a, s, _: admin.cb_dashboard(cb, a, s),
            "adm:users": lambda cb, a, s, _: admin.cb_users(cb, a, s, 0),
            "adm:user_toggle_ban": lambda cb, a, s, args: admin.cb_toggle_ban(cb, a, s, int(args[0])),
            "adm:jobs": lambda cb, a, s, _: admin.cb_jobs(cb, a, s),
            "adm:health": lambda cb, a, s, _: admin.cb_health(cb, a, s),
            "adm:maintenance": lambda cb, a, s, _: admin.cb_toggle_maintenance(cb, a, s),
            "adm:audit": lambda cb, a, s, _: admin.cb_audit_logs(cb, a, s),
            "adm:settings": lambda cb, a, s, _: admin.cb_app_settings(cb, a, s),
            "adm:page": lambda cb, a, s, args: admin.cb_paginate(cb, a, s, int(args[0]) if args else 0),
        }

    async def dispatch(self, callback: Any, actor: ActorContext) -> None:
        raw_data = getattr(callback, "data", "") or ""
        try:
            base_id, args = parse_callback_data(raw_data)
            spec = CALLBACK_REGISTRY[base_id]
            if spec.auth_scope == "admin":
                require_admin(actor, self._services.settings.admin_id)
            handler_fn = self.handlers[base_id]
            await handler_fn(callback, actor, self._services, args)
        except AuthorizationError as exc:
            await callback.answer(str(exc), show_alert=True)
        except Exception as exc:
            await callback.answer(f"Action error: {str(exc)[:150]}", show_alert=True)


def build_services(
    settings: Settings,
    repo: MetadataRepository | None = None,
    encryptor: AEADProvider | None = None,
    mtproto: MTProtoClientAdapter | None = None,
) -> AppServices:
    """Assemble the complete dependency graph."""
    active_repo = repo or InMemoryMetadataRepository()
    active_encryptor = encryptor or SessionEncryptor(settings.encryption_key)
    active_mtproto = mtproto or TelethonMTProtoAdapter(settings.telegram_api_id, settings.telegram_api_hash)

    user_service = UserService(
        active_repo,
        admin_id=settings.admin_id,
        max_batch_limit=settings.invitation_batch_limit,
        min_delay=settings.min_operation_delay_seconds,
    )
    account_service = AccountService(
        repo=active_repo,
        encryptor=active_encryptor,
        mtproto=active_mtproto,
        auth_base_url=settings.session_auth_base_url,
        auth_secret=settings.session_auth_secret,
        auth_ttl_seconds=settings.session_auth_ttl_seconds,
    )
    buffer_store = InMemoryBufferStore()
    file_service = InMemoryFileService(
        buffer_store=buffer_store,
        max_file_size_bytes=settings.max_file_size_bytes,
        max_records_per_file=settings.max_records_per_file,
    )
    extraction_service = ExtractionService(
        account_service=account_service,
        mtproto=active_mtproto,
        buffer_store=buffer_store,
        max_records=settings.max_records_per_file,
    )
    channel_service = ChannelService(
        repo=active_repo,
        account_service=account_service,
        mtproto=active_mtproto,
    )
    job_service = JobService(active_repo, max_concurrent_jobs=settings.max_concurrent_jobs)
    invitation_service = InvitationService(
        repo=active_repo,
        account_service=account_service,
        channel_service=channel_service,
        buffer_store=buffer_store,
        job_service=job_service,
        mtproto=active_mtproto,
        max_batch_limit=settings.invitation_batch_limit,
        min_delay_seconds=settings.min_operation_delay_seconds,
    )
    return AppServices(
        settings=settings,
        repo=active_repo,
        user_service=user_service,
        account_service=account_service,
        buffer_store=buffer_store,
        file_service=file_service,
        extraction_service=extraction_service,
        channel_service=channel_service,
        job_service=job_service,
        invitation_service=invitation_service,
    )


def build_aiogram_dispatcher(services: AppServices) -> tuple["Bot", "Dispatcher"]:
    """Construct configured aiogram Bot and Dispatcher with all routers and middlewares."""
    if not AIOGRAM_AVAILABLE:
        raise RuntimeError("aiogram 3.x is required to run the live Telegram Bot API runtime.")

    settings = services.settings
    logger = configure_structured_logging(
        level=settings.log_level,
        secrets_to_redact=(
            settings.bot_token,
            settings.telegram_api_hash,
            settings.database_password,
            settings.encryption_key,
            settings.session_auth_secret,
        ),
    )

    bot = Bot(token=settings.bot_token)
    dp = Dispatcher()
    router = Router()

    throttling_mw = ThrottlingMiddleware(requests_per_minute=settings.rate_limit_requests_per_minute)
    auth_mw = AuthorizationMiddleware(services.user_service)
    log_mw = StructuredLoggingMiddleware(logger)

    for observer in (router.message, router.callback_query):
        observer.middleware(log_mw)
        observer.middleware(throttling_mw)
        observer.middleware(auth_mw)

    cb_dispatcher = CallbackDispatcher(services)

    @router.message(Command("start"))
    async def _start(message: Message, actor: ActorContext) -> None:
        await start.cmd_start(message, actor, services)

    @router.message(Command("help"))
    async def _help(message: Message, actor: ActorContext) -> None:
        await help_handlers.cmd_help(message, actor, services)

    @router.message(Command("account"))
    async def _account(message: Message, actor: ActorContext) -> None:
        await account.cmd_account(message, actor, services)

    @router.message(Command("extract"))
    async def _extract(message: Message, actor: ActorContext) -> None:
        await extraction.cmd_extract(message, actor, services)

    @router.message(Command("files"))
    async def _files(message: Message, actor: ActorContext) -> None:
        await file_processing.cmd_files(message, actor, services)

    @router.message(Command("channels"))
    async def _channels(message: Message, actor: ActorContext) -> None:
        await channels.cmd_channels(message, actor, services)

    @router.message(Command("jobs"))
    async def _jobs(message: Message, actor: ActorContext) -> None:
        await jobs.cmd_jobs(message, actor, services)

    @router.message(Command("settings"))
    async def _settings(message: Message, actor: ActorContext) -> None:
        await settings_handlers.cmd_settings(message, actor, services)

    @router.message(Command("status"))
    async def _status(message: Message, actor: ActorContext) -> None:
        await start.cmd_status(message, actor, services)

    @router.message(Command("cancel"))
    async def _cancel(message: Message, actor: ActorContext) -> None:
        await start.cmd_cancel(message, actor, services)

    @router.message(Command("admin"))
    async def _admin(message: Message, actor: ActorContext) -> None:
        await admin.cmd_admin(message, actor, services)

    @router.message(Command("users"))
    async def _users(message: Message, actor: ActorContext) -> None:
        await admin.cmd_users(message, actor, services)

    @router.message(Command("stats"))
    async def _stats(message: Message, actor: ActorContext) -> None:
        await admin.cmd_stats(message, actor, services)

    @router.message(Command("health"))
    async def _health(message: Message, actor: ActorContext) -> None:
        await admin.cmd_health(message, actor, services)

    @router.message(Command("maintenance"))
    async def _maintenance(message: Message, actor: ActorContext) -> None:
        await admin.cmd_maintenance(message, actor, services)

    @router.message(Command("ban"))
    async def _ban(message: Message, actor: ActorContext) -> None:
        parts = (message.text or "").split(maxsplit=1)
        if len(parts) < 2 or not parts[1].isdigit():
            await message.answer("Usage: /ban <telegram_user_id>")
            return
        await admin.cmd_ban(message, actor, services, int(parts[1]))

    @router.message(Command("unban"))
    async def _unban(message: Message, actor: ActorContext) -> None:
        parts = (message.text or "").split(maxsplit=1)
        if len(parts) < 2 or not parts[1].isdigit():
            await message.answer("Usage: /unban <telegram_user_id>")
            return
        await admin.cmd_unban(message, actor, services, int(parts[1]))

    @router.message(Command("broadcast"))
    async def _broadcast(message: Message, actor: ActorContext) -> None:
        parts = (message.text or "").split(maxsplit=1)
        await admin.cmd_broadcast(message, actor, services, parts[1] if len(parts) > 1 else "")

    @router.message(F.document)
    async def _document(message: Message, actor: ActorContext) -> None:
        doc = message.document
        if doc is None:
            return
        buf = io.BytesIO()
        await bot.download(doc, destination=buf)
        await file_processing.handle_document_upload(message, actor, services, doc.file_name, buf)

    @router.message(F.text)
    async def _wizard_text(message: Message, actor: ActorContext) -> None:
        state_entry = services.states.get(actor.telegram_user_id)
        if state_entry is None:
            await message.answer("Use /start or the menu buttons below to choose an action.")
            return
        state_name, payload = state_entry
        if state_name == "awaiting_extract_target":
            await extraction.handle_target_input(
                message, actor, services, message.text or "", bool(payload.get("active_only", False))
            )
        elif state_name == "awaiting_channel_ref":
            await channels.handle_channel_input(message, actor, services, message.text or "")
        elif state_name == "awaiting_upload_document":
            await message.answer("Please attach a .csv or .txt file as a Telegram document, or send /cancel.")

    @router.callback_query()
    async def _callback(callback: CallbackQuery, actor: ActorContext) -> None:
        await cb_dispatcher.dispatch(callback, actor)

    @router.error()
    async def _on_error(event: Any) -> None:
        exc = getattr(event, "exception", None)
        if isinstance(exc, (AuthorizationError, ThrottlingError)):
            return
        logger.error("unhandled_bot_error type=%s", type(exc).__name__)

    dp.include_router(router)
    return bot, dp


async def register_bot_commands(bot: "Bot") -> None:
    """Register Telegram Bot command suggestions for end users."""
    if not AIOGRAM_AVAILABLE:
        return
    await bot.set_my_commands([
        BotCommand(command="start", description="Open main management menu"),
        BotCommand(command="account", description="Manage linked MTProto account"),
        BotCommand(command="extract", description="Extract authorized group IDs"),
        BotCommand(command="files", description="Process CSV/TXT in memory"),
        BotCommand(command="channels", description="Verify & select destination channel"),
        BotCommand(command="jobs", description="Monitor & cancel background jobs"),
        BotCommand(command="settings", description="Adjust delays & batch limits"),
        BotCommand(command="status", description="Check workspace status"),
        BotCommand(command="cancel", description="Cancel active workflow & purge RAM"),
        BotCommand(command="help", description="View commands & safety guide"),
        BotCommand(command="admin", description="Admin dashboard (ADMIN_ID only)"),
    ])

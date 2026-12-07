"""Application entry point with startup validation and graceful shutdown."""

from __future__ import annotations

import asyncio
import signal

from dotenv import load_dotenv

from app.bot import build_aiogram_dispatcher, build_services, register_bot_commands
from app.config import Settings


async def run_bot() -> None:
    load_dotenv()
    settings = Settings.from_env()
    services = build_services(settings)
    bot, dp = build_aiogram_dispatcher(services)
    await register_bot_commands(bot)

    stop_event = asyncio.Event()
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        try:
            loop.add_signal_handler(sig, stop_event.set)
        except NotImplementedError:
            pass

    polling_task = asyncio.create_task(dp.start_polling(bot))
    try:
        await stop_event.wait()
    finally:
        await services.job_service.shutdown()
        polling_task.cancel()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(run_bot())

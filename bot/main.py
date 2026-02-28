from __future__ import annotations

import asyncio
import logging
import os
import sys

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_app.settings")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
django.setup()

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.redis import RedisStorage

from bot.handlers import start_router, premium_router, payment_router, admin_router
from bot.middlewares import RateLimitMiddleware, LoggingMiddleware, UserRegistrationMiddleware
from core.config import settings
from core.logging import get_logger, setup_logging

setup_logging()
logger = get_logger(__name__)


async def main() -> None:
    logger.info("bot_starting", version="1.0.0")

    bot = Bot(
        token=settings.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    storage = RedisStorage.from_url(settings.REDIS_URL)
    dp = Dispatcher(storage=storage)

    dp.message.middleware(LoggingMiddleware())
    dp.message.middleware(RateLimitMiddleware())
    dp.message.middleware(UserRegistrationMiddleware())

    dp.include_router(admin_router)
    dp.include_router(start_router)
    dp.include_router(premium_router)
    dp.include_router(payment_router)

    await bot.delete_webhook(drop_pending_updates=True)

    try:
        logger.info("bot_polling_started")
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    except Exception as e:
        logger.critical("bot_crashed", error=str(e), exc_info=True)
        raise
    finally:
        await bot.session.close()
        logger.info("bot_stopped")


if __name__ == "__main__":
    asyncio.run(main())

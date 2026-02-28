from __future__ import annotations

import time
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import Message, TelegramObject

from core.config import settings
from core.logging import get_logger

logger = get_logger(__name__)

_rate_data: Dict[int, list] = {}


class RateLimitMiddleware(BaseMiddleware):
    def __init__(
        self,
        limit: int = settings.RATE_LIMIT_MESSAGES,
        period: int = settings.RATE_LIMIT_PERIOD,
    ):
        self.limit = limit
        self.period = period

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        if not isinstance(event, Message) or not event.from_user:
            return await handler(event, data)

        user_id = event.from_user.id
        now = time.time()

        if user_id not in _rate_data:
            _rate_data[user_id] = []

        _rate_data[user_id] = [t for t in _rate_data[user_id] if now - t < self.period]

        if len(_rate_data[user_id]) >= self.limit:
            logger.warning(
                "rate_limit_exceeded",
                user_id=user_id,
                count=len(_rate_data[user_id]),
            )
            await event.answer(
                f"⚠️ Juda ko'p so'rov! {self.period} soniya ichida {self.limit} ta so'rov yuborishingiz mumkin."
            )
            return None

        _rate_data[user_id].append(now)
        return await handler(event, data)

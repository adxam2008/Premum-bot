from __future__ import annotations

import time
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import Message, TelegramObject

from core.logging import get_logger

logger = get_logger(__name__)


class LoggingMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        start = time.monotonic()

        if isinstance(event, Message) and event.from_user:
            logger.info(
                "incoming_message",
                user_id=event.from_user.id,
                username=event.from_user.username,
                text=event.text[:100] if event.text else None,
                content_type=event.content_type,
            )

        result = await handler(event, data)
        elapsed = time.monotonic() - start

        logger.debug("handler_completed", elapsed_ms=round(elapsed * 1000, 2))
        return result

from __future__ import annotations

from typing import Optional

from core.logging import get_logger

from .models import TelegramUser
from .repository import UserRepository

logger = get_logger(__name__)


class UserService:
    def __init__(self, repository: Optional[UserRepository] = None):
        self._repo = repository or UserRepository()

    def register_or_update(
        self,
        telegram_id: int,
        username: Optional[str] = None,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
    ) -> tuple[TelegramUser, bool]:
        user, created = self._repo.get_or_create(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
            last_name=last_name,
        )
        logger.info(
            "user_registered" if created else "user_updated",
            telegram_id=telegram_id,
            username=username,
        )
        return user, created

    def save_phone(self, telegram_id: int, phone: str) -> Optional[TelegramUser]:
        user = self._repo.update_phone(telegram_id, phone)
        if user:
            logger.info("user_phone_saved", telegram_id=telegram_id)
        return user

    def get_user(self, telegram_id: int) -> Optional[TelegramUser]:
        return self._repo.get_by_telegram_id(telegram_id)

from __future__ import annotations

from typing import Optional

from django.db import IntegrityError

from .models import TelegramUser


class UserRepository:
    def get_by_telegram_id(self, telegram_id: int) -> Optional[TelegramUser]:
        try:
            return TelegramUser.objects.get(telegram_id=telegram_id)
        except TelegramUser.DoesNotExist:
            return None

    def get_or_create(
        self,
        telegram_id: int,
        username: Optional[str] = None,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
    ) -> tuple[TelegramUser, bool]:
        user, created = TelegramUser.objects.get_or_create(
            telegram_id=telegram_id,
            defaults={
                "username": username,
                "first_name": first_name,
                "last_name": last_name,
            },
        )
        if not created:
            updated = False
            if user.username != username:
                user.username = username
                updated = True
            if user.first_name != first_name:
                user.first_name = first_name
                updated = True
            if updated:
                user.save(update_fields=["username", "first_name", "updated_at"])
        return user, created

    def update_phone(self, telegram_id: int, phone: str) -> Optional[TelegramUser]:
        updated = TelegramUser.objects.filter(telegram_id=telegram_id).update(phone=phone)
        if updated:
            return self.get_by_telegram_id(telegram_id)
        return None

    def exists(self, telegram_id: int) -> bool:
        return TelegramUser.objects.filter(telegram_id=telegram_id).exists()

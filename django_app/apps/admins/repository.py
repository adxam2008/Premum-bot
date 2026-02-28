from __future__ import annotations

from typing import List

from django.core.cache import cache

from core.config import settings

from .models import BotAdmin

ADMIN_CACHE_KEY = "bot_admin_ids"
ADMIN_CACHE_TTL = 300


class AdminRepository:
    def get_admin_ids(self) -> List[int]:
        cached = cache.get(ADMIN_CACHE_KEY)
        if cached is not None:
            return cached

        db_admins = list(
            BotAdmin.objects.filter(is_active=True).values_list("telegram_id", flat=True)
        )
        env_admins = settings.admin_ids_list
        all_admins = list(set(db_admins + env_admins))
        cache.set(ADMIN_CACHE_KEY, all_admins, ADMIN_CACHE_TTL)
        return all_admins

    def is_admin(self, telegram_id: int) -> bool:
        return telegram_id in self.get_admin_ids()

    def invalidate_cache(self) -> None:
        cache.delete(ADMIN_CACHE_KEY)

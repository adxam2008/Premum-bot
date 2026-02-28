from __future__ import annotations

from typing import List

from core.logging import get_logger

from .repository import AdminRepository

logger = get_logger(__name__)


class AdminService:
    def __init__(self, repository: AdminRepository | None = None):
        self._repo = repository or AdminRepository()

    def is_admin(self, telegram_id: int) -> bool:
        result = self._repo.is_admin(telegram_id)
        if not result:
            logger.warning("unauthorized_admin_access", telegram_id=telegram_id)
        return result

    def get_admin_ids(self) -> List[int]:
        return self._repo.get_admin_ids()

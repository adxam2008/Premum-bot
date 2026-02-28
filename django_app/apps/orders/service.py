from __future__ import annotations

from typing import List, Optional

from core.logging import get_logger

from .models import Order, OrderStatus, PriceConfig
from .repository import OrderRepository, PriceConfigRepository

logger = get_logger(__name__)


class OrderService:
    def __init__(
        self,
        order_repo: Optional[OrderRepository] = None,
        price_repo: Optional[PriceConfigRepository] = None,
    ):
        self._order_repo = order_repo or OrderRepository()
        self._price_repo = price_repo or PriceConfigRepository()

    def get_prices(self) -> List[PriceConfig]:
        return self._price_repo.get_all_active()

    def get_price(self, duration_months: int) -> Optional[PriceConfig]:
        return self._price_repo.get_by_duration(duration_months)

    def has_pending_order(self, user_telegram_id: int) -> bool:
        return self._order_repo.has_pending_order(user_telegram_id)

    def create_order(
        self,
        user_id: int,
        user_telegram_id: int,
        duration_months: int,
    ) -> Optional[Order]:
        if self._order_repo.has_pending_order(user_telegram_id):
            logger.warning(
                "duplicate_order_attempt",
                user_telegram_id=user_telegram_id,
            )
            return None

        price_config = self._price_repo.get_by_duration(duration_months)
        if not price_config:
            logger.error("price_not_found", duration_months=duration_months)
            return None

        order = self._order_repo.create(
            user_id=user_id,
            duration_months=duration_months,
            price=float(price_config.price),
        )
        logger.info(
            "order_created",
            order_id=order.pk,
            user_telegram_id=user_telegram_id,
            duration_months=duration_months,
            price=float(price_config.price),
        )
        return order

    def approve_order(self, order_id: int) -> Optional[Order]:
        order = self._order_repo.update_status(order_id, OrderStatus.APPROVED)
        if order:
            logger.info("order_approved", order_id=order_id)
        return order

    def reject_order(self, order_id: int, reason: Optional[str] = None) -> Optional[Order]:
        order = self._order_repo.update_status(
            order_id,
            OrderStatus.REJECTED,
            admin_note=reason,
        )
        if order:
            logger.info("order_rejected", order_id=order_id, reason=reason)
        return order

    def get_order(self, order_id: int) -> Optional[Order]:
        return self._order_repo.get_by_id(order_id)

    def get_expired_orders(self, hours: int = 24) -> List[Order]:
        return self._order_repo.get_expired_pending(hours)

    def expire_order(self, order_id: int) -> Optional[Order]:
        order = self._order_repo.update_status(order_id, OrderStatus.EXPIRED)
        if order:
            logger.info("order_expired", order_id=order_id)
        return order

from __future__ import annotations

from typing import List, Optional

from django.db import transaction

from .models import Order, OrderStatus, PriceConfig


class OrderRepository:
    def get_by_id(self, order_id: int) -> Optional[Order]:
        try:
            return Order.objects.select_related("user").get(pk=order_id)
        except Order.DoesNotExist:
            return None

    def get_pending_by_user(self, user_telegram_id: int) -> Optional[Order]:
        return (
            Order.objects.filter(
                user__telegram_id=user_telegram_id,
                status=OrderStatus.PENDING,
            )
            .select_related("user")
            .first()
        )

    def has_pending_order(self, user_telegram_id: int) -> bool:
        return Order.objects.filter(
            user__telegram_id=user_telegram_id,
            status=OrderStatus.PENDING,
        ).exists()

    @transaction.atomic
    def create(self, user_id: int, duration_months: int, price: float) -> Order:
        from django_app.apps.users.models import TelegramUser
        user = TelegramUser.objects.get(pk=user_id)
        return Order.objects.create(
            user=user,
            duration_months=duration_months,
            price=price,
            status=OrderStatus.PENDING,
        )

    @transaction.atomic
    def update_status(
        self,
        order_id: int,
        status: OrderStatus,
        admin_note: Optional[str] = None,
    ) -> Optional[Order]:
        order = self.get_by_id(order_id)
        if not order:
            return None
        order.status = status
        if admin_note:
            order.admin_note = admin_note
        order.save(update_fields=["status", "admin_note", "updated_at"])
        return order

    def get_all_pending(self) -> List[Order]:
        return list(Order.objects.filter(status=OrderStatus.PENDING).select_related("user"))

    def get_expired_pending(self, hours: int = 24) -> List[Order]:
        from django.utils import timezone
        from datetime import timedelta
        cutoff = timezone.now() - timedelta(hours=hours)
        return list(
            Order.objects.filter(
                status=OrderStatus.PENDING,
                created_at__lt=cutoff,
            ).select_related("user")
        )


class PriceConfigRepository:
    def get_all_active(self) -> List[PriceConfig]:
        return list(PriceConfig.objects.filter(is_active=True).order_by("duration_months"))

    def get_by_duration(self, duration_months: int) -> Optional[PriceConfig]:
        try:
            return PriceConfig.objects.get(duration_months=duration_months, is_active=True)
        except PriceConfig.DoesNotExist:
            return None

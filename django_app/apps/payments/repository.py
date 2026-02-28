from __future__ import annotations

from typing import Optional

from .models import PaymentProof


class PaymentRepository:
    def create(
        self,
        order_id: int,
        file_id: str,
        file_type: str = "photo",
        file_size: Optional[int] = None,
    ) -> PaymentProof:
        return PaymentProof.objects.create(
            order_id=order_id,
            file_id=file_id,
            file_type=file_type,
            file_size=file_size,
        )

    def get_by_order(self, order_id: int) -> Optional[PaymentProof]:
        try:
            return PaymentProof.objects.get(order_id=order_id)
        except PaymentProof.DoesNotExist:
            return None

    def exists_for_order(self, order_id: int) -> bool:
        return PaymentProof.objects.filter(order_id=order_id).exists()

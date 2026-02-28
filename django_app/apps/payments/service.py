from __future__ import annotations

from typing import Optional

from core.logging import get_logger

from .models import PaymentProof
from .repository import PaymentRepository

logger = get_logger(__name__)

ALLOWED_FILE_TYPES = {"photo", "document"}
MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024


class PaymentService:
    def __init__(self, repository: Optional[PaymentRepository] = None):
        self._repo = repository or PaymentRepository()

    def validate_file(
        self,
        file_type: str,
        file_size: Optional[int] = None,
    ) -> tuple[bool, str]:
        if file_type not in ALLOWED_FILE_TYPES:
            return False, f"Fayl turi qabul qilinmaydi. Ruxsat etilgan: {', '.join(ALLOWED_FILE_TYPES)}"
        if file_size and file_size > MAX_FILE_SIZE_BYTES:
            return False, f"Fayl hajmi {MAX_FILE_SIZE_BYTES // 1024 // 1024}MB dan oshmasligi kerak"
        return True, ""

    def save_proof(
        self,
        order_id: int,
        file_id: str,
        file_type: str = "photo",
        file_size: Optional[int] = None,
    ) -> Optional[PaymentProof]:
        valid, error = self.validate_file(file_type, file_size)
        if not valid:
            logger.warning(
                "payment_proof_invalid",
                order_id=order_id,
                file_type=file_type,
                error=error,
            )
            return None

        proof = self._repo.create(
            order_id=order_id,
            file_id=file_id,
            file_type=file_type,
            file_size=file_size,
        )
        logger.info("payment_proof_saved", order_id=order_id, file_type=file_type)
        return proof

    def get_proof(self, order_id: int) -> Optional[PaymentProof]:
        return self._repo.get_by_order(order_id)

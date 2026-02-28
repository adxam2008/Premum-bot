from django.db import models

from django_app.apps.orders.models import Order


class PaymentProof(models.Model):
    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name="payment_proof",
        db_index=True,
    )
    file_id = models.CharField(max_length=512)
    file_type = models.CharField(max_length=50, default="photo")
    file_size = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = "payments"
        db_table = "payment_proofs"
        verbose_name = "To'lov cheki"
        verbose_name_plural = "To'lov cheklari"

    def __str__(self) -> str:
        return f"PaymentProof for Order#{self.order_id}"

from decimal import Decimal

from django.db import models

from django_app.apps.users.models import TelegramUser


class PriceConfig(models.Model):
    duration_months = models.PositiveIntegerField(unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        app_label = "orders"
        db_table = "price_configs"
        ordering = ["duration_months"]
        verbose_name = "Narx konfiguratsiya"
        verbose_name_plural = "Narx konfiguratsiyalar"

    def __str__(self) -> str:
        return f"{self.duration_months} oy - {self.price} so'm"


class OrderStatus(models.TextChoices):
    PENDING = "pending", "Kutilmoqda"
    APPROVED = "approved", "Tasdiqlangan"
    REJECTED = "rejected", "Rad etilgan"
    EXPIRED = "expired", "Muddati o'tgan"


class Order(models.Model):
    user = models.ForeignKey(
        TelegramUser,
        on_delete=models.CASCADE,
        related_name="orders",
        db_index=True,
    )
    duration_months = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=OrderStatus.choices,
        default=OrderStatus.PENDING,
        db_index=True,
    )
    admin_note = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        app_label = "orders"
        db_table = "orders"
        indexes = [
            models.Index(fields=["user", "status"]),
            models.Index(fields=["status", "created_at"]),
            models.Index(fields=["created_at"]),
        ]
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"

    def __str__(self) -> str:
        return f"Order#{self.pk} - {self.user} - {self.status}"

    @property
    def is_pending(self) -> bool:
        return self.status == OrderStatus.PENDING

    @property
    def duration_label(self) -> str:
        labels = {1: "1 oy", 3: "3 oy", 6: "6 oy", 12: "12 oy"}
        return labels.get(self.duration_months, f"{self.duration_months} oy")

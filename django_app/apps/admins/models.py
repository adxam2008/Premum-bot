from django.db import models


class BotAdmin(models.Model):
    telegram_id = models.BigIntegerField(unique=True, db_index=True)
    username = models.CharField(max_length=255, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = "admins"
        db_table = "bot_admins"
        verbose_name = "Bot Admin"
        verbose_name_plural = "Bot Adminlar"

    def __str__(self) -> str:
        return f"Admin({self.telegram_id}, @{self.username})"

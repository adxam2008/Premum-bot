from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="TelegramUser",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("telegram_id", models.BigIntegerField(unique=True)),
                ("username", models.CharField(blank=True, max_length=255, null=True)),
                ("first_name", models.CharField(blank=True, max_length=255, null=True)),
                ("last_name", models.CharField(blank=True, max_length=255, null=True)),
                ("phone", models.CharField(blank=True, max_length=20, null=True)),
                ("is_blocked", models.BooleanField(default=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "verbose_name": "Foydalanuvchi",
                "verbose_name_plural": "Foydalanuvchilar",
                "db_table": "telegram_users",
            },
        ),
        migrations.AddIndex(
            model_name="telegramuser",
            index=models.Index(fields=["telegram_id"], name="telegram_us_telegra_idx"),
        ),
        migrations.AddIndex(
            model_name="telegramuser",
            index=models.Index(fields=["username"], name="telegram_us_usernam_idx"),
        ),
        migrations.AddIndex(
            model_name="telegramuser",
            index=models.Index(fields=["created_at"], name="telegram_us_created_idx"),
        ),
    ]

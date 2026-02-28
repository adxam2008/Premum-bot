from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="BotAdmin",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("telegram_id", models.BigIntegerField(unique=True)),
                ("username", models.CharField(blank=True, max_length=255, null=True)),
                ("is_active", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "verbose_name": "Bot Admin",
                "verbose_name_plural": "Bot Adminlar",
                "db_table": "bot_admins",
            },
        ),
        migrations.AddIndex(
            model_name="botadmin",
            index=models.Index(fields=["telegram_id"], name="bot_admins_telegra_idx"),
        ),
    ]

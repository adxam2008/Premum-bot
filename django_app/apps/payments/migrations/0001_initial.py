from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ("orders", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="PaymentProof",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("order", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="payment_proof", to="orders.order")),
                ("file_id", models.CharField(max_length=512)),
                ("file_type", models.CharField(default="photo", max_length=50)),
                ("file_size", models.PositiveIntegerField(blank=True, null=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "verbose_name": "To'lov cheki",
                "verbose_name_plural": "To'lov cheklari",
                "db_table": "payment_proofs",
            },
        ),
    ]

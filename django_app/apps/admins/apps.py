from django.apps import AppConfig


class AdminsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "django_app.apps.admins"
    label = "admins"
    verbose_name = "Adminlar"

from .base import *  # noqa

DEBUG = True
ALLOWED_HOSTS = ["*"]

DATABASES["default"]["OPTIONS"] = {"connect_timeout": 10}  # noqa
from __future__ import annotations

import os
from functools import lru_cache
from typing import List

from pydantic import field_validator
from pydantic_settings import BaseSettings


class BotSettings(BaseSettings):
    BOT_TOKEN: str
    ADMIN_IDS: str = ""

    @property
    def admin_ids_list(self) -> List[int]:
        if not self.ADMIN_IDS:
            return []
        return [int(x.strip()) for x in self.ADMIN_IDS.split(",") if x.strip()]


class DatabaseSettings(BaseSettings):
    POSTGRES_DB: str = "telegram_premium"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "password"
    POSTGRES_HOST: str = "postgres"
    POSTGRES_PORT: int = 5432
    DATABASE_URL: str = ""

    @property
    def dsn(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL
        return (
            f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )


class RedisSettings(BaseSettings):
    REDIS_URL: str = "redis://redis:6379/0"
    CELERY_BROKER_URL: str = "redis://redis:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://redis:6379/2"


class PaymentSettings(BaseSettings):
    PAYMENT_CARD_NUMBER: str = ""
    PAYMENT_CARD_HOLDER: str = ""
    PAYMENT_BANK_NAME: str = ""


class RateLimitSettings(BaseSettings):
    RATE_LIMIT_MESSAGES: int = 30
    RATE_LIMIT_PERIOD: int = 60


class LoggingSettings(BaseSettings):
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"


class Settings(
    BotSettings,
    DatabaseSettings,
    RedisSettings,
    PaymentSettings,
    RateLimitSettings,
    LoggingSettings,
):
    DJANGO_ENV: str = "development"
    DEBUG: bool = True

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()

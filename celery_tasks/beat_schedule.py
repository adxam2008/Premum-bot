from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = {
    "cleanup-expired-orders": {
        "task": "celery_tasks.tasks.cleanup.cleanup_expired_orders",
        "schedule": crontab(minute=0, hour="*/6"),
    },
}

from __future__ import annotations

import logging

from celery_tasks.app import app

logger = logging.getLogger(__name__)


@app.task(name="celery_tasks.tasks.cleanup.cleanup_expired_orders")
def cleanup_expired_orders() -> dict:
    import django
    django.setup()

    from django_app.apps.orders.service import OrderService

    service = OrderService()
    expired = service.get_expired_orders(hours=24)
    count = 0
    for order in expired:
        service.expire_order(order.pk)
        count += 1

    logger.info(f"Expired orders tozalandi: {count} ta")
    return {"expired_count": count}

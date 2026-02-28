from __future__ import annotations
import asyncio
import logging
from celery_tasks.app import app

logger = logging.getLogger(__name__)


@app.task(
    bind=True,
    max_retries=3,
    default_retry_delay=60,
    name="celery_tasks.tasks.notifications.notify_admins_new_order",
)
def notify_admins_new_order(self, order_id: int) -> None:
    try:
        import django
        django.setup()
        from django_app.apps.orders.repository import OrderRepository
        from django_app.apps.admins.repository import AdminRepository
        from core.config import settings

        order_repo = OrderRepository()
        admin_repo = AdminRepository()

        order = order_repo.get_by_id(order_id)
        if not order:
            logger.warning(f"Order {order_id} topilmadi")
            return

        admin_ids = admin_repo.get_admin_ids()
        if not admin_ids:
            logger.warning("Admin topilmadi")
            return

        asyncio.run(_send_admin_notifications(order, admin_ids, settings.BOT_TOKEN))
        logger.info(f"Admin xabarlari yuborildi: order_id={order_id}")
    except Exception as exc:
        logger.error(f"Admin notification error: {exc}", exc_info=True)
        self.retry(exc=exc)


async def _send_admin_notifications(order, admin_ids: list, bot_token: str) -> None:
    from aiogram import Bot
    bot = Bot(token=bot_token)
    try:
        from bot.keyboards.inline import admin_order_keyboard

        username = f"@{order.user.username}" if order.user.username else "username yo'q"
        text = (
            f"\U0001f6a8 <b>Yangi buyurtma #{order.pk}</b>\n\n"
            f"\U0001f464 Foydalanuvchi: {username}\n"
            f"\U0001f194 Telegram ID: <code>{order.user.telegram_id}</code>\n"
            f"\U0001f4de Telefon: {order.user.phone or 'N/A'}\n"
            f"\u23f1 Muddat: {order.duration_label}\n"
            f"\U0001f4b0 Narx: {order.price:,.0f} so'm\n\n"
            f"\U0001f4e6 Premium yuborish uchun:\n"
            f"https://t.me/premiumbot\n"
            f"Yoki: tg://user?id={order.user.telegram_id}"
        )
        keyboard = admin_order_keyboard(order.pk)

        for admin_id in admin_ids:
            try:
                await bot.send_message(
                    chat_id=admin_id,
                    text=text,
                    reply_markup=keyboard,
                    parse_mode="HTML",
                )
            except Exception as e:
                logger.warning(f"Admin {admin_id} ga xabar yuborishda xato: {e}")
    finally:
        await bot.session.close()
from __future__ import annotations

from aiogram import Router
from aiogram.types import CallbackQuery
from asgiref.sync import sync_to_async

from bot.filters.admin import IsAdminFilter
from core.logging import get_logger
from django_app.apps.orders.service import OrderService
from django_app.apps.payments.service import PaymentService

logger = get_logger(__name__)
router = Router(name="admin")
router.callback_query.filter(IsAdminFilter())

_order_service = OrderService()
_payment_service = PaymentService()


@router.callback_query(lambda c: c.data and c.data.startswith("admin:approve:"))
async def handle_approve(callback: CallbackQuery) -> None:
    order_id = int(callback.data.split(":")[2])

    approve = sync_to_async(_order_service.approve_order)
    order = await approve(order_id)

    if not order:
        await callback.answer("❌ Buyurtma topilmadi", show_alert=True)
        return

    await callback.message.edit_text(
        callback.message.text + "\n\n✅ <b>TASDIQLANDI</b>",
        parse_mode="HTML",
    )

    try:
        await callback.bot.send_message(
            chat_id=order.user.telegram_id,
            text=(
                f"✅ <b>Premium faollashtirildi!</b>\n\n"
                f"📋 Buyurtma #{order.pk}\n"
                f"⏱ Muddat: {order.duration_label}\n\n"
                f"🎉 Tabriklaymiz! Telegram Premium hisobingizga qo'shildi."
            ),
            parse_mode="HTML",
        )
    except Exception as e:
        logger.warning("user_notification_failed", user_id=order.user.telegram_id, error=str(e))

    logger.info("order_approved_by_admin", order_id=order_id, admin_id=callback.from_user.id)
    await callback.answer("✅ Buyurtma tasdiqlandi")


@router.callback_query(lambda c: c.data and c.data.startswith("admin:reject:"))
async def handle_reject(callback: CallbackQuery) -> None:
    order_id = int(callback.data.split(":")[2])

    reject = sync_to_async(_order_service.reject_order)
    order = await reject(order_id, reason="Admin tomonidan rad etildi")

    if not order:
        await callback.answer("❌ Buyurtma topilmadi", show_alert=True)
        return

    await callback.message.edit_text(
        callback.message.text + "\n\n❌ <b>RAD ETILDI</b>",
        parse_mode="HTML",
    )

    try:
        await callback.bot.send_message(
            chat_id=order.user.telegram_id,
            text=(
                f"❌ <b>Buyurtma rad etildi</b>\n\n"
                f"📋 Buyurtma #{order.pk}\n\n"
                f"Muammo bo'lsa admin bilan bog'laning."
            ),
            parse_mode="HTML",
        )
    except Exception as e:
        logger.warning("user_notification_failed", user_id=order.user.telegram_id, error=str(e))

    logger.info("order_rejected_by_admin", order_id=order_id, admin_id=callback.from_user.id)
    await callback.answer("❌ Buyurtma rad etildi")
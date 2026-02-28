from __future__ import annotations

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, PhotoSize, Document
from asgiref.sync import sync_to_async

from bot.handlers.premium import PremiumOrderStates
from bot.keyboards.reply import main_menu_keyboard
from core.logging import get_logger
from django_app.apps.orders.service import OrderService
from django_app.apps.payments.service import PaymentService
from celery_tasks.tasks.notifications import notify_admins_new_order

logger = get_logger(__name__)
router = Router(name="payment")

_order_service = OrderService()
_payment_service = PaymentService()

MAX_FILE_SIZE = 10 * 1024 * 1024


@router.message(
    PremiumOrderStates.waiting_payment_proof,
    F.photo | F.document,
)
async def handle_payment_proof(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    user_id = data.get("user_id")
    duration_months = data.get("duration_months")

    if not user_id or not duration_months:
        await state.clear()
        await message.answer("❌ Sessiya xatosi. Qaytadan boshlang.", reply_markup=main_menu_keyboard())
        return

    file_id = None
    file_type = None
    file_size = None

    if message.photo:
        photo: PhotoSize = message.photo[-1]
        file_id = photo.file_id
        file_type = "photo"
        file_size = photo.file_size
    elif message.document:
        doc: Document = message.document
        if doc.mime_type and not doc.mime_type.startswith("image/"):
            await message.answer("❌ Faqat rasm fayllari qabul qilinadi (JPEG, PNG).")
            return
        file_id = doc.file_id
        file_type = "document"
        file_size = doc.file_size

    if file_size and file_size > MAX_FILE_SIZE:
        await message.answer("❌ Fayl hajmi 10MB dan oshmasligi kerak.")
        return

    create_order = sync_to_async(_order_service.create_order)
    order = await create_order(
        user_id=user_id,
        user_telegram_id=message.from_user.id,
        duration_months=duration_months,
    )

    if not order:
        await state.clear()
        await message.answer(
            "⚠️ Sizda allaqachon ko'rib chiqilayotgan buyurtma mavjud.\n"
            "Iltimos, kuting.",
            reply_markup=main_menu_keyboard(),
        )
        return

    save_proof = sync_to_async(_payment_service.save_proof)
    proof = await save_proof(
        order_id=order.pk,
        file_id=file_id,
        file_type=file_type,
        file_size=file_size,
    )

    if not proof:
        logger.error("payment_proof_save_failed", order_id=order.pk)
        await message.answer("❌ Chekni saqlashda xato yuz berdi. Qaytadan urinib ko'ring.")
        return

    await state.clear()

    await message.answer(
        f"✅ <b>Buyurtmangiz qabul qilindi!</b>\n\n"
        f"📋 Buyurtma raqami: <b>#{order.pk}</b>\n"
        f"⏱ Muddat: <b>{order.duration_label}</b>\n"
        f"💰 Summa: <b>{order.price:,.0f} so'm</b>\n\n"
        f"⏳ Admin tekshiruvidan so'ng xabar beramiz.",
        reply_markup=main_menu_keyboard(),
        parse_mode="HTML",
    )

    notify_admins_new_order.delay(order.pk)
    logger.info("order_submitted", order_id=order.pk, user_telegram_id=message.from_user.id)


@router.message(PremiumOrderStates.waiting_payment_proof)
async def handle_invalid_proof(message: Message) -> None:
    await message.answer(
        "❌ Iltimos, to'lov chekini rasm (photo) yoki dokument sifatida yuboring."
    )
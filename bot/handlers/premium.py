from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, CallbackQuery
from asgiref.sync import sync_to_async

from bot.keyboards.inline import duration_selection_keyboard
from bot.keyboards.reply import phone_request_keyboard, main_menu_keyboard
from bot.utils.validators import validate_phone_number
from core.logging import get_logger
from django_app.apps.orders.service import OrderService
from django_app.apps.users.service import UserService

logger = get_logger(__name__)
router = Router(name="premium")

_order_service = OrderService()
_user_service = UserService()


class PremiumOrderStates(StatesGroup):
    waiting_phone = State()
    waiting_duration = State()
    waiting_payment_proof = State()


@router.message(lambda m: m.text in ["💎 Premium olish", "💰 Narxlar"])
async def show_prices(message: Message, state: FSMContext) -> None:
    get_prices = sync_to_async(_order_service.get_prices)
    prices = await get_prices()

    if not prices:
        await message.answer("❌ Hozircha narxlar mavjud emas. Iltimos, keyinroq urinib ko'ring.")
        return

    text = "💎 <b>Telegram Premium narxlari</b>\n\n"
    for price in prices:
        from bot.keyboards.inline import _duration_label
        text += f"• {_duration_label(price.duration_months)}: <b>{price.price:,.0f} so'm</b>\n"

    if message.text == "💰 Narxlar":
        await message.answer(text, parse_mode="HTML")
        return

    has_pending = sync_to_async(_order_service.has_pending_order)
    if await has_pending(message.from_user.id):
        await message.answer(
            "⚠️ Sizda hali ko'rib chiqilmagan buyurtma mavjud.\n"
            "Yangi buyurtma berish uchun avvalgi buyurtma ko'rib chiqilishini kuting."
        )
        return

    get_user = sync_to_async(_user_service.get_user)
    db_user = await get_user(message.from_user.id)

    if db_user and db_user.phone:
        await state.update_data(phone=db_user.phone, user_id=db_user.pk)
        await state.set_state(PremiumOrderStates.waiting_duration)
        await message.answer(
            text + "\n\nObuna muddatini tanlang:",
            reply_markup=duration_selection_keyboard(prices),
            parse_mode="HTML",
        )
    else:
        await state.set_state(PremiumOrderStates.waiting_phone)
        await message.answer(
            "📱 Telefon raqamingizni yuboring yoki ulashing:",
            reply_markup=phone_request_keyboard(),
        )


@router.message(PremiumOrderStates.waiting_phone)
async def handle_phone(message: Message, state: FSMContext) -> None:
    phone_str = None

    if message.contact:
        phone_str = message.contact.phone_number
    elif message.text:
        phone_str = message.text.strip()

    if not phone_str:
        await message.answer("❌ Telefon raqam noto'g'ri. Qaytadan kiriting:")
        return

    valid, formatted = validate_phone_number(phone_str)
    if not valid:
        await message.answer(
            "❌ Telefon raqam noto'g'ri formatda.\n"
            "Misol: +998901234567 yoki 901234567"
        )
        return

    save_phone = sync_to_async(_user_service.save_phone)
    db_user = await save_phone(message.from_user.id, formatted)

    if not db_user:
        await message.answer("❌ Xato yuz berdi. Iltimos, qaytadan urinib ko'ring.")
        return

    await state.update_data(phone=formatted, user_id=db_user.pk)
    await state.set_state(PremiumOrderStates.waiting_duration)

    get_prices = sync_to_async(_order_service.get_prices)
    prices = await get_prices()
    await message.answer(
        "✅ Telefon raqam saqlandi.\n\nObuna muddatini tanlang:",
        reply_markup=duration_selection_keyboard(prices),
    )


@router.callback_query(lambda c: c.data and c.data.startswith("duration:"), PremiumOrderStates.waiting_duration)
async def handle_duration_selection(callback: CallbackQuery, state: FSMContext) -> None:
    duration_months = int(callback.data.split(":")[1])

    get_price = sync_to_async(_order_service.get_price)
    price_config = await get_price(duration_months)

    if not price_config:
        await callback.answer("❌ Bu muddat mavjud emas", show_alert=True)
        return

    await state.update_data(duration_months=duration_months, price=float(price_config.price))
    await state.set_state(PremiumOrderStates.waiting_payment_proof)

    from core.config import settings
    await callback.message.edit_text(
        f"💳 <b>To'lov ma'lumotlari</b>\n\n"
        f"📋 Muddat: <b>{price_config.duration_months} oy</b>\n"
        f"💰 Summa: <b>{price_config.price:,.0f} so'm</b>\n\n"
        f"🏦 Bank: <b>{settings.PAYMENT_BANK_NAME}</b>\n"
        f"💳 Karta: <code>{settings.PAYMENT_CARD_NUMBER}</code>\n"
        f"👤 Egasi: <b>{settings.PAYMENT_CARD_HOLDER}</b>\n\n"
        f"✅ To'lovni amalga oshirib, chek (screenshot) rasmini yuboring:",
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(lambda c: c.data == "cancel")
async def handle_cancel(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await callback.message.edit_text("❌ Bekor qilindi.")
    await callback.message.answer("Asosiy menyu:", reply_markup=main_menu_keyboard())
    await callback.answer()


@router.message(lambda m: m.text == "🔙 Orqaga")
@router.message(lambda m: m.text == "❌ Bekor qilish")
async def handle_back(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer("Asosiy menyu:", reply_markup=main_menu_keyboard())
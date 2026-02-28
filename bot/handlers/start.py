from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from bot.keyboards.reply import main_menu_keyboard
from core.logging import get_logger

logger = get_logger(__name__)
router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    user = message.from_user
    name = user.first_name or "Foydalanuvchi"
    logger.info("start_command", user_id=user.id, username=user.username)

    await message.answer(
        f"👋 Salom, <b>{name}</b>!\n\n"
        f"🌟 <b>Telegram Premium</b> sotib olish botiga xush kelibsiz!\n\n"
        f"Quyidagi menyudan foydalaning:",
        reply_markup=main_menu_keyboard(),
        parse_mode="HTML",
    )


@router.message(lambda m: m.text == "📞 Admin bilan aloqa")
async def contact_admin(message: Message) -> None:
    from core.config import settings
    admin_ids = settings.admin_ids_list

    await message.answer(
        "📞 <b>Admin bilan bog'lanish</b>\n\n"
        "Savollaringiz bo'lsa, quyidagi admin bilan bog'laning:\n"
        "@Salimov_1501",
        parse_mode="HTML",
    )

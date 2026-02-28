from typing import List

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from django_app.apps.orders.models import PriceConfig


def duration_selection_keyboard(prices: List[PriceConfig]) -> InlineKeyboardMarkup:
    buttons = []
    for price in prices:
        label = _duration_label(price.duration_months)
        buttons.append(
            [
                InlineKeyboardButton(
                    text=f"{label} - {price.price:,.0f} so'm",
                    callback_data=f"duration:{price.duration_months}",
                )
            ]
        )
    buttons.append([InlineKeyboardButton(text="❌ Bekor qilish", callback_data="cancel")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def admin_order_keyboard(order_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Tasdiqlash",
                    callback_data=f"admin:approve:{order_id}",
                ),
                InlineKeyboardButton(
                    text="❌ Rad etish",
                    callback_data=f"admin:reject:{order_id}",
                ),
            ]
        ]
    )


def confirm_order_keyboard(order_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Ha, buyurtma beraman", callback_data=f"confirm:{order_id}")]
        ]
    )


def _duration_label(months: int) -> str:
    labels = {1: "1 oy", 3: "3 oy", 6: "6 oy", 12: "12 oy (1 yil)"}
    return labels.get(months, f"{months} oy")

from aiogram.filters import BaseFilter
from aiogram.types import Message, CallbackQuery
from asgiref.sync import sync_to_async

from django_app.apps.admins.service import AdminService

_admin_service = AdminService()


class IsAdminFilter(BaseFilter):
    async def __call__(self, event: Message | CallbackQuery) -> bool:
        if isinstance(event, Message):
            user_id = event.from_user.id if event.from_user else None
        else:
            user_id = event.from_user.id if event.from_user else None

        if not user_id:
            return False

        is_admin = sync_to_async(_admin_service.is_admin)
        return await is_admin(user_id)
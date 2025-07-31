from aiogram.filters import BaseFilter
from aiogram.types import CallbackQuery

from src.database import redis
from src.telegram_bot.utils import cached_user_id


class CheckUserInRedis(BaseFilter):
    async def __call__(self, callback: CallbackQuery) -> bool:
        user_data = callback.model_dump()['from_user']
        user_in_redis = bool(await redis.exists(user_data['username']))

        if not user_in_redis:
            await cached_user_id(user_id=user_data['id'], name=user_data['username'])
            return True

        await callback.answer(text='Ограничение на 30 секунд')
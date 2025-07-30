from typing import Callable, Dict, Any, Awaitable

from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery

from src.telegram_bot.loggers import logger_command
from src.telegram_bot.utils import search_track_name_keyboard


class LoggerCallbackMiddleware(BaseMiddleware):
    def __init__(self, name: str):
        self.logger = logger_command(name=name)

    async def __call__(
        self,
        handler: Callable[[CallbackQuery, Dict[str, Any]], Awaitable[Any]],
        event: CallbackQuery,
        data: Dict[str, Any],
    ) -> Any:
        try:
            user_data = event.from_user
            user_id = user_data.id
            user_name = f'@{user_data.username}'
            user_full_name = user_data.full_name
            user_command = search_track_name_keyboard(
                event.model_dump()['message']['reply_markup']['inline_keyboard'], event.data,
            )

            self.logger.info(
                msg=f"{user_id} | {user_name} | {user_full_name} | {user_command} |",
            )

            await handler(event, data)
        except Exception as e:
            self.logger.error(
                msg=f"{user_id} | {user_name} | {user_full_name} | {user_command} |",
                exc_info=e,
            )


class LoggerCommandMiddleware(BaseMiddleware):
    def __init__(self, name: str):
        self.logger = logger_command(name=name)

    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any],
    ) -> Any:
        try:
            user_data = event.from_user
            user_id = user_data.id
            user_name = f'@{user_data.username}'
            user_full_name = user_data.full_name
            user_command = event.text

            self.logger.info(
                msg=f"{user_id} | {user_name} | {user_full_name} | {user_command} |",
            )

            await handler(event, data)
        except Exception as e:
            self.logger.error(
                msg=f"{user_id} | {user_name} | {user_full_name} | {user_command} |",
                exc_info=e,
            )

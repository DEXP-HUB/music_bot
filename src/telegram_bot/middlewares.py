from typing import Callable, Dict, Any, Awaitable

from aiogram import BaseMiddleware
from aiogram.types import Message

from src.telegram_bot.loggers import logger_command


class LoggerMiddleware(BaseMiddleware):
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
            user_command = event.text
            user_name = f'@{user_data.username}'
            user_full_name = user_data.full_name

            self.logger.info(
                msg=f"{user_id} | {user_name} | {user_full_name} | {user_command} |",
            )

            await handler(event, data)
        except Exception as e:
            self.logger.error(
                msg=f"{user_id} | {user_name} | {user_full_name} | {user_command} |",
                exc_info=e,
            )
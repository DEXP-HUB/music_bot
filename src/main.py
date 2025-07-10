import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher

from src.youtube_api import main_router
from src.config import settings


bot = Bot(token=settings.TEST_BOT_TOKEN)
dispatcher = Dispatcher()
dispatcher.include_routers(main_router)


async def main():
    await dispatcher.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(
        level=logging.DEBUG,
        stream=sys.stdout,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        # filename='bot.log',
        # filemode='a',
    )
    asyncio.run(main())
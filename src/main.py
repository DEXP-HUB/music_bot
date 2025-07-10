import asyncio
import logging
import sys
import pathlib
import os

from dotenv import load_dotenv

from aiogram import Bot, Dispatcher

from src.youtube_api import main_router


env_path = pathlib.Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

bot = Bot(token=os.getenv("TEST_BOT_TOKEN"))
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
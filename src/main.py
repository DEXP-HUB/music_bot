import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher

from src.youtube_api import main_router


bot = Bot(token='7118796148:AAF05rJp1LEx7CHYajAbwVF45s1w_lv2-vg')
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
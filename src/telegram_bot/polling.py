import asyncio

from .bot import bot
from .dispatcher import dispatcher


async def start_polling():
    await bot.delete_webhook()
    await dispatcher.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(start_polling())

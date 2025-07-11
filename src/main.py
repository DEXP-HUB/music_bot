import asyncio
import logging
import sys

import uvicorn
from aiogram import Bot, Dispatcher
from aiogram.types import Update
from fastapi import FastAPI, Request, HTTPException

from src.youtube_api import main_router
from src.config import settings


token_bot = (settings.PROD_BOT_TOKEN if settings.ENV == 'dev' else settings.TEST_BOT_TOKEN)
app = FastAPI()
bot = Bot(token=token_bot)
dispatcher = Dispatcher()
dispatcher.include_routers(main_router)


@app.on_event("startup")
async def on_startup():
    print("start")
    await bot.set_webhook(
        url=f'{settings.WEB_HOOK_URL}{settings.WEB_HOOK_PATH}',
        secret_token=settings.WEB_HOOK_SECRET,
    )


@app.post(settings.WEB_HOOK_PATH)
async def webhook(request: Request):
    print('update')
    if request.headers.get("X-Telegram-Bot-Api-Secret-Token") != settings.WEB_HOOK_SECRET:
        raise HTTPException(status_code=403, detail="Invalid secret token")

    data = await request.json()
    update = Update.model_validate(data)
    await dispatcher.feed_update(bot, update)
    return {"ok": True}


@app.on_event("shutdown")
async def on_shutdown():
    print("shutdown")
    await bot.delete_webhook()


# async def main():
    # uvicorn.run(app=app, host='0.0.0.0', port=80)


if __name__ == '__main__':
    uvicorn.run(app=app, host='localhost', port=8000)
    # logging.basicConfig(
    #     level=logging.DEBUG,
    #     stream=sys.stdout,
    #     format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    #     filename='bot.log',
    #     filemode='a',
    # )
    # await main()
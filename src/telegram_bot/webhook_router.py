from fastapi import APIRouter, Request, HTTPException
from aiogram.types import Update

from .bot import bot
from .dispatcher import dispatcher
from .config import settings
from .webhook import lifespan


webhook_router = APIRouter(lifespan=lifespan)


@webhook_router.post(settings.webhook.web_hook_path)
async def response_status(request: Request):
    if request.headers.get("X-Telegram-Bot-Api-Secret-Token") != settings.WEB_HOOK_SECRET:
        raise HTTPException(status_code=403, detail="Invalid secret token")

    data = await request.json()
    update = Update.model_validate(data)
    await dispatcher.feed_update(bot, update)
    return {"ok": True}

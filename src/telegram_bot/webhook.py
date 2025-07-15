from contextlib import asynccontextmanager

from fastapi import APIRouter

from .bot import bot
from .config import settings


@asynccontextmanager
async def lifespan(router: APIRouter):
    await bot.set_webhook(
        url=f'{settings.webhook.web_hook_url}{settings.webhook.web_hook_path}',
        secret_token=settings.WEB_HOOK_SECRET,
    )
    yield
    await bot.delete_webhook()

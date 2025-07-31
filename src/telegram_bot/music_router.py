import asyncio

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from src.telegram_bot.utils import search_track_name_keyboard
from src.telegram_bot.services import process_track
from src.telegram_bot.buttons import CreateInlineKeyboard
from src.telegram_bot.filters import CheckUserInRedis
from src.telegram_bot.middlewares import (
    LoggerCommandMiddleware, LoggerCallbackMiddleware,
)


music_router = Router(name=__name__)
music_router.message.middleware(LoggerCommandMiddleware(name='Music Router Command'))
music_router.callback_query.middleware(LoggerCallbackMiddleware(name='Music Router Callback'))


@music_router.message(F.text)
async def get_keyboard_tracks(message: Message):
    track_name = message.text
    keyboard = CreateInlineKeyboard(artist_name=track_name, limit=5, filter_type='songs')
    await message.answer(
        text=f'Вот найденные треки по запросу "{track_name}"',
        reply_markup=keyboard.create_keyboard(),
    )


@music_router.callback_query(CheckUserInRedis())
async def get_music(callback: CallbackQuery):
    await callback.answer(text='Получение трека...')
    inline_keyboard = callback.model_dump()['message']['reply_markup']['inline_keyboard']
    track_name = search_track_name_keyboard(
        inline_keyboard=inline_keyboard, callback_data=callback.data,
    )
    track_id = callback.data
    asyncio.create_task(process_track(track_id, track_name, callback))
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

from src.telegram_bot.middlewares import LoggerCommandMiddleware

command_router = Router(name='Command Router')
command_router.message.middleware(LoggerCommandMiddleware(name='Command Router'))


@command_router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(
        text='Привет! Я — Kifara, бот, который помогает находить и '
        'отправлять музыку прямо из YouTube Music. С моей помощью ты можешь: '
        '🎵 Искать треки по названию или исполнителю 📥 '
        'Скачивать музыку в формате MP3 '
        '🔍 Получать информацию о песнях, альбомах и артистах. '
        'Просто отправь мне название песни или исполнителя, и я найду нужный трек для тебя.',
    )
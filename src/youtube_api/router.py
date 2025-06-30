from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import CommandStart

from .client import download_track
from .utils import delete_file


router = Router(name=__name__)


@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(
        text='Привет! Я — Kifara, бот, который помогает находить и '
        'отправлять музыку прямо из YouTube Music. С моей помощью ты можешь: '
        '🎵 Искать треки по названию или исполнителю 📥 '
        'Скачивать музыку в формате MP3 '
        '🔍 Получать информацию о песнях, альбомах и артистах. '
        'Просто отправь мне название песни или исполнителя, и я найду нужный трек для тебя.',
    )


@router.message(F.text)
async def get_track(message: Message):
    await message.answer(text='Downloading track...')
    track_name = message.text
    download_track(track_name=track_name)
    audio_file = FSInputFile(
        path=f'src/youtube_api/music/{track_name}.mp3', filename=track_name,
    )
    await message.answer_audio(audio=audio_file)
    delete_file(relative_path=f'youtube_api/music/{track_name}.mp3')

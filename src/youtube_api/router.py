from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import CommandStart, Command

from .client import download_track


router = Router(name=__name__)


@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(text='Hello')


@router.message(Command('track'))
async def get_track(message: Message):
    await message.answer(text='Downloading track...')
    download_track(artist_name='Кино', track_name='Группа крови')
    audio_file = FSInputFile(
        path='src/youtube_api/music/Группа крови.mp3', filename='Группа крови.mp3',
    )
    await message.answer_audio(audio=audio_file)
from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import CommandStart, Command

from .client import download_track


router = Router(name=__name__)


@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(text='Hello')


@router.message(F.text)
async def get_track(message: Message):
    await message.answer(text='Downloading track...')
    track_name = message.text
    download_track(track_name=track_name)
    audio_file = FSInputFile(
        path=f'src/youtube_api/music/Группа крови.mp3', filename=track_name,
    )
    await message.answer_audio(audio=audio_file)
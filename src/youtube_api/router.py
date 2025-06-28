from aiogram import Router
from aiogram.types import Message, FSInputFile
from aiogram.filters import CommandStart, Command


router = Router(name=__name__)


@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(text='Hello')


@router.message(Command('track'))
async def get_track(message: Message):
    audio_file = FSInputFile(
        path='src/youtube_api/music/Группа крови.mp3', filename='Группа крови.mp3',
    )
    await message.answer_audio(audio=audio_file)
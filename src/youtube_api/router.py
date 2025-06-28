from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart, Command


router = Router(name=__name__)


@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(text='Hello')


@router.message(Command('track'))
async def get_track(message: Message):
    await message.answer(text='Your track')
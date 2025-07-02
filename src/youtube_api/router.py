from aiogram import Router, F
from aiogram.types import Message, FSInputFile, CallbackQuery
from aiogram.filters import CommandStart

from .client import download_track
from .utils import delete_file
from .button import CreateInlineKeyboard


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
    # await message.answer(text='Downloading track...')
    track_name = message.text
    keyboard = CreateInlineKeyboard(artist_name=track_name, limit=5, filter_type='songs')
    await message.answer(
        text=f'Ищу трек: {track_name}...',
        reply_markup=keyboard.create_keyboard(),
    )
    # download_track(track_name=track_name)
    # audio_file = FSInputFile(
    #     path=f'src/youtube_api/music/{track_name}.mp3', filename=track_name,
    # )
    # await message.answer_audio(audio=audio_file)
    # delete_file(relative_path=f'youtube_api/music/{track_name}.mp3')


@router.callback_query(F.data)
async def callback_music(callback: CallbackQuery):
    await callback.answer(text='This is a music callback!')
    print(callback.data)
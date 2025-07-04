from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart

from .client import download_track
from .utils import delete_file, get_slice_string, get_fsinput_obj
from .buttons import CreateInlineKeyboard
from .services import search_track_name_keyboard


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
async def get_keyboard_tracks(message: Message):
    track_name = message.text
    keyboard = CreateInlineKeyboard(artist_name=track_name, limit=5, filter_type='songs')
    await message.answer(
        text=f'Вот найденные треки по запросу "{track_name}"',
        reply_markup=keyboard.create_keyboard(),
    )


@router.callback_query(F.data)
async def get_music(callback: CallbackQuery):
    await callback.answer(text='Dowdloading track...')
    inline_keyboard = callback.model_dump()['message']['reply_markup']['inline_keyboard']
    track_name = search_track_name_keyboard(
        inline_keyboard=inline_keyboard, callback_data=callback.data,
    )
    track_id = callback.data
    download_track(track_id=track_id, track_name=track_name)
    audio = get_fsinput_obj(
        path_file=f'src/youtube_api/music/{track_name}.mp3',
        name_file=track_name,
        format_file='mp3',
    )
    await callback.message.answer_audio(audio=audio, caption=f'Трек: {track_name}')
    delete_file(relative_path=f'/youtube_api/music/{track_name}.mp3')

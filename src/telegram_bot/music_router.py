from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from ..youtube_api.client import download_track
from ..youtube_api.utils import delete_file
from .utils import get_fsinput_obj
from .buttons import CreateInlineKeyboard
from ..youtube_api.services import search_track_name_keyboard


music_router = Router(name=__name__)


@music_router.message(F.text)
async def get_keyboard_tracks(message: Message):
    track_name = message.text
    keyboard = CreateInlineKeyboard(artist_name=track_name, limit=5, filter_type='songs')
    await message.answer(
        text=f'Вот найденные треки по запросу "{track_name}"',
        reply_markup=keyboard.create_keyboard(),
    )


@music_router.callback_query(F.data)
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

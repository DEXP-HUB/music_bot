from aiogram.types import CallbackQuery

from .utils import get_fsinput_obj, search_track_name_keyboard
from .schemas import TrackData
from ..youtube_api.client import download_track
from ..youtube_api.utils import delete_file


async def process_track(track_data: TrackData) -> None:
    await download_track(track_id=track_data.track_id, track_name=track_data.track_name)
    await track_data.callback.message.answer_audio(audio=track_data.audio, caption=f'Трек: {track_data.track_name}')
    delete_file(relative_path=f'/youtube_api/music/{track_data.track_name}.mp3')


def data_process_track(callback: CallbackQuery):
    inline_keyboard = callback.model_dump()['message']['reply_markup']['inline_keyboard']
    track_name = search_track_name_keyboard(
        inline_keyboard=inline_keyboard, callback_data=callback.data,
    )
    audio = get_fsinput_obj(
        path_file=f'src/youtube_api/music/{track_name}.mp3',
        name_file=track_name,
        format_file='mp3',
    )
    return TrackData(track_name=track_name, track_id=callback.data, callback=callback, audio=audio)
from aiogram.types import CallbackQuery

from .utils import get_fsinput_obj
from ..youtube_api.client import download_track
from ..youtube_api.utils import delete_file


async def process_track(track_id: str, track_name: str, callback: CallbackQuery) -> None:
    await download_track(track_id=track_id, track_name=track_name)
    audio = get_fsinput_obj(
        path_file=f'src/youtube_api/music/{track_name}.mp3',
        name_file=track_name,
        format_file='mp3',
    )
    await callback.message.answer_audio(audio=audio, caption=f'Трек: {track_name}')
    delete_file(relative_path=f'/youtube_api/music/{track_name}.mp3')
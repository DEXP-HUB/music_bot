import asyncio

from yt_dlp import YoutubeDL

from .config import YdlSettings
from .utils import get_url_track


async def download_track(track_id, track_name):
    url = await get_url_track(track_id)
    settings = YdlSettings().model_dump(by_alias=True)
    ydl_params, ydl_post_processors = settings['ydl'], settings['ydl_post_processors']
    ydl_params['postprocessors'] = [ydl_post_processors]
    ydl_params['outtmpl'] += f'{track_name}.%(ext)s'
    with YoutubeDL(ydl_params) as ydl:
        await asyncio.to_thread(lambda: ydl.download([url]))
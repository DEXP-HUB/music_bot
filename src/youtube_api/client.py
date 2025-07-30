import asyncio

from typing import List

from yt_dlp import YoutubeDL
from ytmusicapi import YTMusic

from .config import YdlSettings
from .utils import get_url_track


async def download_track(track_id: str, track_name: str):
    url = get_url_track(track_id)
    settings = YdlSettings().model_dump(by_alias=True)
    ydl_params, ydl_post_processors = settings['ydl'], settings['ydl_post_processors']
    ydl_params['postprocessors'] = [ydl_post_processors]
    ydl_params['outtmpl'] += f'{track_name}.%(ext)s'
    with YoutubeDL(ydl_params) as ydl:
        await asyncio.to_thread(lambda: ydl.download([url]))


def search_tracks(track_name: str, limit: str = 1, filter_type: str = 'songs') -> List[dict]:
    ytmusic = YTMusic()
    tracks_data = ytmusic.search(f"{track_name}", filter=filter_type, limit=limit)
    return tracks_data
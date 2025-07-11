import yt_dlp

from .config import YdlSettings
from .utils import get_url_track


def download_track(track_id, track_name):
    url = get_url_track(track_id=track_id)
    settings = YdlSettings(TRACK_NAME=track_name).model_dump()
    with yt_dlp.YoutubeDL(settings) as ydl:
        ydl.download([url])
import yt_dlp

from .config import ydl_opts
from .services import get_url_track


def download_track(track_name):
    url = get_url_track(track_name=track_name)
    with yt_dlp.YoutubeDL(ydl_opts(track_name)) as ydl:
        ydl.download([url])
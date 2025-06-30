import yt_dlp
from ytmusicapi import YTMusic

from .config import ydl_opts


def url_track_id(track_name):
    ytmusic = YTMusic()
    results = ytmusic.search(f"{track_name}", filter="songs")
    if results:
        song = results[0]
        return f"https://music.youtube.com/watch?v={song['videoId']}"


def download_track(track_name):
    url = url_track_id(track_name)
    with yt_dlp.YoutubeDL(ydl_opts(track_name)) as ydl:
        ydl.download([url])
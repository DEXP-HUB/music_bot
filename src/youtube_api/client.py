import yt_dlp
from ytmusicapi import YTMusic

from .config import YDL_OPTS


def url_video_id(artist_name, track_name):
    ytmusic = YTMusic()
    results = ytmusic.search(f"{artist_name} {track_name}", filter="songs")
    if results:
        song = results[0]
        return f"https://music.youtube.com/watch?v={song['videoId']}"


def download_track(artist_name, track_name):
    url = url_video_id(artist_name, track_name)
    with yt_dlp.YoutubeDL(YDL_OPTS) as ydl:
        ydl.download([url])
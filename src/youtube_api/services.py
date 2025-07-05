from typing import List, Dict

from ytmusicapi import YTMusic


class TracksData:
    def __init__(self, track_name: str, limit: int = 1, filter_type: str = 'songs'):
        self.tracks_data = search_tracks(track_name, limit=limit, filter_type=filter_type)

    def get_names(self) -> List[str]:
        return [track['title'] for track in self.tracks_data]

    def get_artists_names(self) -> List[str]:
        return [track['artists'][0]['name'] for track in self.tracks_data]

    def get_tracks_ids(self) -> List[str]:
        return [track['videoId'] for track in self.tracks_data]


def search_tracks(track_name: str, limit: str = 1, filter_type: str = 'songs') -> List[dict]:
    ytmusic = YTMusic()
    tracks_data = ytmusic.search(f"{track_name}", filter=filter_type, limit=limit)
    return tracks_data


def search_track_name_keyboard(
    inline_keyboard: List[List[Dict[str, str | None]]], callback_data: str,
) -> str:
    for button in inline_keyboard:
        if button[0]['callback_data'] == callback_data:
            return button[0]['text']
from typing import List

# from ytmusicapi import YTMusic

from src.youtube_api.client import search_tracks


class TracksData:
    def __init__(self, track_name: str, limit: int = 1, filter_type: str = 'songs'):
        self.tracks_data = search_tracks(
            track_name=track_name, limit=limit, filter_type=filter_type,
        )

    def get_names(self) -> List[str]:
        return [track['title'] for track in self.tracks_data]

    def get_artists_names(self) -> List[str]:
        return [track['artists'][0]['name'] for track in self.tracks_data]

    def get_tracks_ids(self) -> List[str]:
        return [track['videoId'] for track in self.tracks_data]
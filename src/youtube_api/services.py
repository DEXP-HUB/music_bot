from ytmusicapi import YTMusic


class TracksData:
    def __init__(self, track_name, limit=1, filter_type='songs'):
        self.tracks_data = search_tracks(track_name, limit=limit, filter_type=filter_type)

    def get_names(self):
        return [track['title'] for track in self.tracks_data]

    def get_artist_names(self):
        return [track['artists'][0]['name'] for track in self.tracks_data]

    def get_track_ids(self):
        return [track['videoId'] for track in self.tracks_data]


def search_tracks(track_name, limit=1, filter_type='songs'):
    ytmusic = YTMusic()
    tracks_data = ytmusic.search(f"{track_name}", filter=filter_type, limit=limit)
    return tracks_data


def get_url_track(track_name, limit=1, filter_type='songs'):
    tracks_data = search_tracks(track_name, limit=limit, filter_type=filter_type)
    url = f"https://music.youtube.com/watch?v={tracks_data[0]['videoId']}"
    return url

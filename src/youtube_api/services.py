from ytmusicapi import YTMusic


def search_tracks(track_name, limit=1, filter_type='songs'):
    ytmusic = YTMusic()
    tracks = ytmusic.search(f"{track_name}", filter=filter_type, limit=limit)
    return tracks


def get_url_track(track_name, limit=1, filter_type='songs'):
    tracks = search_tracks(track_name, limit=limit, filter_type=filter_type)
    url = f"https://music.youtube.com/watch?v={tracks[0]['videoId']}"
    return url

from ytmusicapi import YTMusic


def search_tracks(track_name, limit=1, filter_type='songs'):
    ytmusic = YTMusic()
    tracks_data = ytmusic.search(f"{track_name}", filter=filter_type, limit=limit)
    return tracks_data


def get_names_tracks(artist_name, limit=5, filter_type='songs'):
    tracks_data = search_tracks(track_name=artist_name, limit=limit, filter_type=filter_type)
    track_names = [track['title'] for track in tracks_data]
    artist_names = [track['artists'][0]['name'] for track in tracks_data]
    cancatenated_names = [f"{artist} - {track}" for artist, track in zip(artist_names, track_names)]
    return cancatenated_names


def get_url_track(track_name, limit=1, filter_type='songs'):
    tracks_data = search_tracks(track_name, limit=limit, filter_type=filter_type)
    url = f"https://music.youtube.com/watch?v={tracks_data[0]['videoId']}"
    return url


print(get_names_tracks('Кино'))  # Example usage to test the function
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


from src.youtube_api.services import TracksData


class CreateInlineKeyboard:
    def __init__(self, artist_name: str, limit: int = 5, filter_type: str = 'songs'):
        self.tracks_data = TracksData(track_name=artist_name, limit=limit, filter_type=filter_type)
        self.names_tracks = self.tracks_data.get_names()
        self.artists_names = self.tracks_data.get_artists_names()
        self.tracks_ids = self.tracks_data.get_tracks_ids()

    def create_keyboard(self) -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text=f"{artist} - {track}",
                        callback_data=track_id,
                    ),
                ] for artist, track, track_id in zip(
                    self.artists_names, self.names_tracks, self.tracks_ids,
                )
            ],
        )

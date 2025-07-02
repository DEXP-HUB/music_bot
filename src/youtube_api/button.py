from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


from .services import get_names_tracks


def create_inline_keyboard(artist_name: str, limit: int = 5, filter_type: str = 'songs'):
    names_tracks = get_names_tracks(
        artist_name=artist_name, limit=limit, filter_type=filter_type,
    )
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=name, callback_data='music')] for name in names_tracks
        ],
    )

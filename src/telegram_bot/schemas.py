from pydantic import BaseModel
from aiogram.types import CallbackQuery, FSInputFile


class TrackData(BaseModel):
    track_name: str
    track_id: str
    callback: CallbackQuery
    audio: FSInputFile

    model_config = {
        "arbitrary_types_allowed": True,
    }
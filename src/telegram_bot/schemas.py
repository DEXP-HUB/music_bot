from pydantic import BaseModel


class TrackData(BaseModel):
    track_name: str
    track_id: str

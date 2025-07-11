from pydantic import BaseModel


class YdlSettings(BaseModel):
    FORMAT: str = 'bestaudio/best'
    TRACK_NAME: str
    OUTTMPL: str = 'src/youtube_api/music/'
    POST_PROCESSORS: list = [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }]

    def model_dump(self):
        return {
            'format': self.FORMAT,
            'outtmpl': f'{self.OUTTMPL}{self.TRACK_NAME}.%(ext)s',
            'postprocessors': self.POST_PROCESSORS,
        }
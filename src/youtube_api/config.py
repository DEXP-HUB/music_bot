YDL_OPTS = {
    'format': 'bestaudio/best',
    'outtmpl': 'src/youtube_api/music/%(title)s.%(ext)s',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
}

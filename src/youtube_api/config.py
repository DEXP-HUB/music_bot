def ydl_opts(track_name):
    return {
        'format': 'bestaudio/best',
        'outtmpl': f'src/youtube_api/music/{track_name}.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

from pathlib import Path


def delete_file(relative_path: str, base_dir: str = 'src') -> bool | None:
    try:
        file_path = Path(f'{base_dir}{relative_path}')
        if file_path.exists() and file_path.is_file():
            file_path.unlink()
            return True

        else:
            return None

    except Exception as e:
        print(f"Ошибка при удалении файла: {e}")


delete_file(relative_path='/youtube_api/music/xtxjm7ciwmc.mp3')
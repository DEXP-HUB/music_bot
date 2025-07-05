import re

from pathlib import Path

from aiogram.types import FSInputFile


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


def get_url_track(track_id: str) -> str:
    url = f"https://music.youtube.com/watch?v={track_id}"
    return url


def get_slice_string(string, pattern, group):
    return re.search(pattern, string).group(group)


def get_fsinput_obj(path_file: str, name_file: str, format_file: str) -> FSInputFile:
    return FSInputFile(
        path=path_file,
        filename=f'{name_file}.{format_file}',
    )
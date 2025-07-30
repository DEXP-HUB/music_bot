from typing import List, Dict

from aiogram.types import FSInputFile


def get_fsinput_obj(path_file: str, name_file: str, format_file: str) -> FSInputFile:
    return FSInputFile(
        path=path_file,
        filename=f'{name_file}.{format_file}',
    )


def search_track_name_keyboard(
    inline_keyboard: List[List[Dict[str, str | None]]], callback_data: str,
) -> str:
    for button in inline_keyboard:
        if button[0]['callback_data'] == callback_data:
            return button[0]['text']
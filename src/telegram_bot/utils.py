from typing import List, Dict

from aiogram.types import FSInputFile

from src.database import redis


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


async def cached_user_id(user_id: str):
    async with redis.pipeline() as pipe:
        await pipe.set(name=f'user:{user_id}', value=user_id, ex=30)
        await pipe.execute()
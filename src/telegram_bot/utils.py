from aiogram.types import FSInputFile


def get_fsinput_obj(path_file: str, name_file: str, format_file: str) -> FSInputFile:
    return FSInputFile(
        path=path_file,
        filename=f'{name_file}.{format_file}',
    )
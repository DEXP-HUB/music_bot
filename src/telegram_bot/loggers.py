import pathlib
import logging


def logger_command(name: str):
    logger = logging.getLogger(name=name)
    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        fmt="%(levelname)s:     %(asctime)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(
        filename=pathlib.Path(__file__).parents[1] / 'bot.log',
        encoding='utf-8',
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger

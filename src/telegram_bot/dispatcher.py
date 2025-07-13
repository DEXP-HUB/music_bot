from aiogram import Dispatcher

from . import main_router


dispatcher = Dispatcher()
dispatcher.include_router(main_router)
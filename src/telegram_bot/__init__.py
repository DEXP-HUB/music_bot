from aiogram import Router

from .music_router import music_router
from .command_router import command_router


main_router = Router(name='main router')
main_router.include_routers(
    command_router,
    music_router,
)

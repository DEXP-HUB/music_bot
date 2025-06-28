from aiogram import Router

from .router import router


main_router = Router(name='main router')
main_router.include_routers(router)

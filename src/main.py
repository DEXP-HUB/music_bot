import uvicorn

from fastapi import FastAPI

from src.telegram_bot.webhook_router import webhook_router
from src.config import uvicorn_log_config


app = FastAPI()
app.include_router(webhook_router)


if __name__ == '__main__':
    uvicorn.run(
        app=app,
        host='0.0.0.0',
        port=8000,
        log_config=uvicorn_log_config,
    )
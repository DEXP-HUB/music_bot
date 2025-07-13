import uvicorn

from fastapi import FastAPI

from src.telegram_bot.webhook_router import webhook_router


app = FastAPI()
app.include_router(webhook_router)


if __name__ == '__main__':
    uvicorn.run(app=app, host='0.0.0.0', port=8000)
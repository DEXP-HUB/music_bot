import pathlib

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    ENV: str
    TEST_BOT_TOKEN: str
    PROD_BOT_TOKEN: str
    WEB_HOOK_URL: str

    model_config = SettingsConfigDict(
        env_file=pathlib.Path(__file__).parent.parent / '.env',
        env_file_encoding='utf-8',
    )


settings = Settings()
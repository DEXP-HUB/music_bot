import pathlib

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    TEST_BOT_TOKEN: str

    model_config = SettingsConfigDict(
        env_file=pathlib.Path(__file__).parent.parent / '.env',
        env_file_encoding='utf-8',
    )


settings = Settings()

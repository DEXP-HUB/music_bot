import pathlib

from pydantic import BaseModel
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    SettingsConfigDict,
    TomlConfigSettingsSource,
)


class WebHook(BaseModel):
    web_hook_address: str
    web_hook_path: str
    drop_pending_updates: bool


class SetMyDescription(BaseModel):
    description: str
    language_code: str


class Settings(BaseSettings):
    BOT_TOKEN: str
    WEB_HOOK_SECRET: str

    webhook: WebHook
    set_my_description: SetMyDescription

    model_config = SettingsConfigDict(
        toml_file=pathlib.Path(__file__).parent / 'config.toml',
        env_file=pathlib.Path(__file__).resolve().parents[2] / '.env',
        env_file_encoding='utf-8',
    )

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        return (
            init_settings,
            dotenv_settings,
            TomlConfigSettingsSource(settings_cls),
            env_settings,
            file_secret_settings,
        )


settings = Settings()
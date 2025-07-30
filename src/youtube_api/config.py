import pathlib

from pydantic import BaseModel, Field
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    SettingsConfigDict,
    TomlConfigSettingsSource,
)


class YdlDirectory(BaseModel):
    format_media: str = Field(alias='format')
    out_tmpl: str = Field(alias='outtmpl')


class YdlPostProcessorsDirectory(BaseModel):
    key: str
    preferredcodec: str
    preferredquality: str


class YdlSettings(BaseSettings):
    ydl: YdlDirectory
    ydl_post_processors: YdlPostProcessorsDirectory

    model_config = SettingsConfigDict(
        toml_file=pathlib.Path(__file__).parent / 'config.toml',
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
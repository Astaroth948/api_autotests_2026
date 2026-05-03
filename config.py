import os
import platform
import sys
from typing import Self

from pydantic_settings import BaseSettings, SettingsConfigDict

from testdata.directories import TestDataDir
from testdata.settings.allure_settings import AllureSettings
from testdata.settings.client_settings import HTTPClientSettings


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=f".env.{os.getenv('ENV', 'local')}", env_file_encoding="utf-8", env_nested_delimiter="."
    )

    http_client_settings: HTTPClientSettings
    allure_settings: AllureSettings

    os_info: str = ''
    python_version: str = ''

    @classmethod
    def initialize(cls) -> Self:
        directories = TestDataDir()
        directories.create_required_directories()

        os_info = f'{platform.system()}, {platform.release()}'
        python_version = f'{sys.version}'

        return Settings(os_info=os_info, python_version=python_version)


settings = Settings.initialize()

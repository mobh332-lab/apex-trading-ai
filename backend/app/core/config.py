from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "APEX TRADING AI"
    environment: str = "development"
    log_level: str = "INFO"
    database_url: str = "postgresql+asyncpg://apex:change-me@localhost:5432/apex"
    redis_url: str = "redis://localhost:6379/0"
    massive_api_key: str | None = Field(default=None, validation_alias="MASSIVE_API_KEY")
    massive_base_url: str = "https://api.massive.com"
    massive_timeout_seconds: float = 15.0


@lru_cache
def get_settings() -> Settings:
    return Settings()

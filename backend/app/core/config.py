from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = Field(default="APEX TRADING AI", validation_alias="APEX_APP_NAME")
    environment: str = Field(default="development", validation_alias="APEX_ENV")
    log_level: str = Field(default="INFO", validation_alias="APEX_LOG_LEVEL")
    database_url: str = Field(
        default="postgresql+asyncpg://apex:change-me-local-only@localhost:5432/apex",
        validation_alias="APEX_DATABASE_URL",
    )
    redis_url: str = Field(
        default="redis://localhost:6379/0", validation_alias="APEX_REDIS_URL"
    )
    massive_api_key: str | None = Field(default=None, validation_alias="MASSIVE_API_KEY")
    massive_base_url: str = "https://api.massive.com"
    massive_timeout_seconds: float = 15.0


@lru_cache
def get_settings() -> Settings:
    return Settings()

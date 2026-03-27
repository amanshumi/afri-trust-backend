from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env.example", ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "AfriTrust API"
    environment: str = "development"
    debug: bool = False
    api_v1_prefix: str = "/api/v1"
    cors_origins: list[str] = []

    @field_validator("cors_origins", mode="before")
    @classmethod
    def split_cors_origins(cls, v: list[str] | str | None) -> list[str]:
        if v is None:
            return []
        if isinstance(v, list):
            return v
        return [part.strip() for part in str(v).split(",") if part.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()

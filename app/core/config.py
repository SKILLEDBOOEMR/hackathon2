from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All configuration lives here. Values come from environment variables
    (or a .env file) and fall back to the defaults below.
    """

    app_name: str = "Hackathon API"
    environment: str = "development"
    debug: bool = True

    # All routes in app/api are mounted under this prefix.
    api_prefix: str = "/api"

    # Frontend origins allowed to call this API.
    cors_origins: list[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
    ]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Cached so the .env file is only read once."""
    return Settings()

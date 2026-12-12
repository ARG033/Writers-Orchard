"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent


class Settings(BaseSettings):
    """Typed Phase 0 application settings."""

    app_name: str = "Writers' Orchard"
    app_env: str = "development"
    app_host: str = "127.0.0.1"
    app_port: int = 8000

    database_url: str = "sqlite:///./writers_orchard.db"
    default_user_id: str = "default-user"

    llm_model: str = "gemini-2.5-flash"
    gemini_api_key: str = ""
    tavily_api_key: str = ""

    categories_path: Path = BASE_DIR / "data" / "categories.json"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Nexus AI ERP"
    app_version: str = "1.0.0"

    database_url: str = "sqlite:///./nexus.db"

    groq_api_key: str = ""
    groq_model: str = "qwen/qwen3-32b"

    qdrant_url: str = "http://localhost:6333"
    redis_url: str = "redis://localhost:6379"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        case_sensitive=False,
    )


@lru_cache
def get_settings():
    return Settings()
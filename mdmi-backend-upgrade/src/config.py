from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    MDMI_ENV: str = "dev"
    DATABASE_URL: str = ""  # e.g., postgresql+psycopg2://mdmi:mdmi@localhost:5432/mdmi
    REDIS_URL: str = "redis://localhost:6379/0"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

@lru_cache
def get_settings() -> "Settings":
    return Settings()

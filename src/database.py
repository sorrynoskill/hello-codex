from pydantic_settings import BaseSettings
from pydantic import Field
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base

class Settings(BaseSettings):
    database_url: str = Field(..., alias="DATABASE_URL")
    redis_url: str = Field(default="redis://localhost:6379/0", alias="REDIS_URL")
    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()

engine = create_engine(settings.database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def db_health() -> bool:
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    return True

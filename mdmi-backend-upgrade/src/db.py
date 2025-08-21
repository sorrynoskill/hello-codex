from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from .config import get_settings

class Base(DeclarativeBase):
    pass

def get_engine():
    settings = get_settings()
    url = settings.DATABASE_URL or "sqlite:///./mdmi.sqlite3"
    connect_args = {}
    if url.startswith("sqlite"):
        connect_args = {"check_same_thread": False}
    engine = create_engine(url, echo=False, future=True, connect_args=connect_args)
    return engine

engine = get_engine()
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

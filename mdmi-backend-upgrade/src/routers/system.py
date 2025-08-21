from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from ..db import get_db, engine
from ..config import get_settings
from ..services import redis_client

router = APIRouter(tags=["system"])

@router.get("/health")
def health():
    return {"status": "ok"}

@router.get("/config")
def config():
    s = get_settings()
    return {"env": s.MDMI_ENV, "has_db": bool(s.DATABASE_URL), "redis": s.REDIS_URL}

@router.get("/db/health")
def db_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"db": "ok"}
    except Exception as e:
        return {"db": "down", "error": str(e)}

@router.get("/cache/health")
def cache_health():
    try:
        redis_client.set("mdmi:ping", "pong", ttl=5)
        val = redis_client.get("mdmi:ping")
        return {"redis": "ok", "value": val}
    except Exception as e:
        return {"redis": "down", "error": str(e)}

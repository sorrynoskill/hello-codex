from fastapi import APIRouter
from ..database import db_health, settings
from ..cache import cache_health

router = APIRouter(prefix="/system", tags=["system"])

@router.get("/db/health")
def db_healthcheck():
    try:
        ok = db_health()
        return {"db": "ok" if ok else "fail"}
    except Exception as e:
        return {"db": "error", "detail": str(e)}

@router.get("/cache/health")
def cache_healthcheck():
    try:
        ok = cache_health()
        return {"redis": "ok" if ok else "fail"}
    except Exception as e:
        return {"redis": "error", "detail": str(e)}

import redis
from .database import settings

r = redis.Redis.from_url(settings.redis_url)

def cache_health() -> bool:
    return bool(r.ping())

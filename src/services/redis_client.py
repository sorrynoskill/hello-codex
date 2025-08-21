from typing import Optional
from redis import Redis
from ..config import get_settings  # adjusted import for package layout

_client: Optional[Redis] = None

def get_client() -> Redis:
    global _client
    if _client is None:
        url = get_settings().REDIS_URL
        _client = Redis.from_url(url, decode_responses=True)
    return _client

def set(key: str, value: str, ttl: int | None = None) -> None:
    get_client().set(name=key, value=value, ex=ttl)

def get(key: str) -> Optional[str]:
    return get_client().get(name=key)

import os
import json
from typing import Optional

USE_REDIS = os.getenv("USE_REDIS", "false").lower() in ("1", "true", "yes")
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")

if USE_REDIS:
    import redis
    redis_client = redis.from_url(REDIS_URL, decode_responses=True)
else:
    redis_client = None
    _local_cache = {}

def cache_get(key: str) -> Optional[str]:
    if USE_REDIS and redis_client:
        return redis_client.get(key)
    return _local_cache.get(key)

def cache_set(key: str, value: str, ex_seconds: int = 3600):
    if USE_REDIS and redis_client:
        redis_client.set(key, value, ex=ex_seconds)
    else:
        _local_cache[key] = value

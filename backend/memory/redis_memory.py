import json
from typing import Any, Dict, List

import redis

from backend.config import get_settings

settings = get_settings()


class RedisMemory:
    """
    Redis-backed memory with local fallback.
    """

    def __init__(self):
        self.local_store: Dict[str, List[Dict[str, Any]]] = {}

        try:
            self.client = redis.from_url(
                settings.REDIS_URL,
                decode_responses=True,
            )
            self.client.ping()
        except Exception:
            self.client = None

    def save(
        self,
        key: str,
        value: Dict[str, Any],
    ) -> Dict[str, Any]:
        if self.client:
            self.client.rpush(key, json.dumps(value))
        else:
            self.local_store.setdefault(key, []).append(value)

        return {
            "status": "success",
            "key": key,
            "saved": True,
        }

    def get(
        self,
        key: str,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        if self.client:
            items = self.client.lrange(key, -limit, -1)
            return [json.loads(item) for item in items]

        return self.local_store.get(key, [])[-limit:]

    def clear(
        self,
        key: str,
    ) -> Dict[str, Any]:
        if self.client:
            self.client.delete(key)
        else:
            self.local_store[key] = []

        return {
            "status": "success",
            "key": key,
            "cleared": True,
        }
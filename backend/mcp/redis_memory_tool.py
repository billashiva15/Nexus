import json
from typing import Any, Dict, List

import redis

from backend.config import get_settings

settings = get_settings()


class RedisMemoryTool:
    """
    Redis memory tool.
    Falls back to local memory if Redis is unavailable.
    """

    def __init__(self):
        self.local_memory: Dict[str, List[Dict[str, Any]]] = {}

        try:
            self.client = redis.from_url(settings.REDIS_URL, decode_responses=True)
            self.client.ping()
        except Exception:
            self.client = None

    def save_memory(
        self,
        session_id: str,
        memory: Dict[str, Any],
    ) -> Dict[str, Any]:
        if self.client:
            key = f"nexus:memory:{session_id}"
            self.client.rpush(key, json.dumps(memory))
        else:
            self.local_memory.setdefault(session_id, []).append(memory)

        return {
            "session_id": session_id,
            "saved": True,
        }

    def get_memory(
        self,
        session_id: str,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        if self.client:
            key = f"nexus:memory:{session_id}"
            items = self.client.lrange(key, -limit, -1)
            return [json.loads(item) for item in items]

        return self.local_memory.get(session_id, [])[-limit:]
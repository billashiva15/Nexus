from datetime import datetime
from typing import Any, Dict, List

from backend.memory.redis_memory import RedisMemory


class UserMemory:
    """
    Stores long-term user preferences and business context.
    """

    def __init__(self):
        self.redis_memory = RedisMemory()

    def _key(
        self,
        user_id: str,
    ) -> str:
        return f"nexus:user_memory:{user_id}"

    def save_preference(
        self,
        user_id: str,
        preference_type: str,
        value: Any,
    ) -> Dict[str, Any]:
        memory = {
            "type": preference_type,
            "value": value,
            "timestamp": datetime.utcnow().isoformat(),
        }

        return self.redis_memory.save(
            key=self._key(user_id),
            value=memory,
        )

    def get_preferences(
        self,
        user_id: str,
        limit: int = 20,
    ) -> List[Dict[str, Any]]:
        return self.redis_memory.get(
            key=self._key(user_id),
            limit=limit,
        )

    def clear_preferences(
        self,
        user_id: str,
    ) -> Dict[str, Any]:
        return self.redis_memory.clear(
            key=self._key(user_id),
        )
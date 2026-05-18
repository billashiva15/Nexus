from datetime import datetime
from typing import Any, Dict, List

from backend.memory.redis_memory import RedisMemory


class SessionMemory:
    """
    Stores short-term session-level memory.
    """

    def __init__(self):
        self.redis_memory = RedisMemory()

    def _key(
        self,
        session_id: str,
    ) -> str:
        return f"nexus:session:{session_id}"

    def add_event(
        self,
        session_id: str,
        event_type: str,
        payload: Dict[str, Any],
    ) -> Dict[str, Any]:
        event = {
            "event_type": event_type,
            "payload": payload,
            "timestamp": datetime.utcnow().isoformat(),
        }

        return self.redis_memory.save(
            key=self._key(session_id),
            value=event,
        )

    def get_events(
        self,
        session_id: str,
        limit: int = 20,
    ) -> List[Dict[str, Any]]:
        return self.redis_memory.get(
            key=self._key(session_id),
            limit=limit,
        )

    def clear_session(
        self,
        session_id: str,
    ) -> Dict[str, Any]:
        return self.redis_memory.clear(
            key=self._key(session_id),
        )
from datetime import datetime
from typing import Dict, List

from backend.memory.redis_memory import RedisMemory


class ConversationMemory:
    """
    Stores chat messages for each session.
    """

    def __init__(self):
        self.redis_memory = RedisMemory()

    def _key(
        self,
        session_id: str,
    ) -> str:
        return f"nexus:conversation:{session_id}"

    def add_message(
        self,
        session_id: str,
        role: str,
        message: str,
    ) -> Dict:
        return self.redis_memory.save(
            key=self._key(session_id),
            value={
                "role": role,
                "message": message,
                "timestamp": datetime.utcnow().isoformat(),
            },
        )

    def get_messages(
        self,
        session_id: str,
        limit: int = 10,
    ) -> List[Dict]:
        return self.redis_memory.get(
            key=self._key(session_id),
            limit=limit,
        )

    def clear_messages(
        self,
        session_id: str,
    ) -> Dict:
        return self.redis_memory.clear(
            key=self._key(session_id),
        )
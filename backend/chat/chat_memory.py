from collections import defaultdict
from typing import Dict, List


class ChatMemory:
    """
    Simple in-memory chat history storage.
    Replace with Redis in production.
    """

    def __init__(self):
        self.memory: Dict[str, List[dict]] = defaultdict(list)

    def add_message(
        self,
        session_id: str,
        role: str,
        message: str,
    ) -> None:
        self.memory[session_id].append(
            {
                "role": role,
                "message": message,
            }
        )

    def get_conversation(
        self,
        session_id: str,
    ) -> List[dict]:
        return self.memory.get(session_id, [])

    def clear_conversation(
        self,
        session_id: str,
    ) -> None:
        self.memory[session_id] = []
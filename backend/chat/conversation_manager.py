from backend.chat.chat_memory import ChatMemory


class ConversationManager:
    """
    Handles conversation storage and retrieval.
    """

    def __init__(self):
        self.memory = ChatMemory()

    def save_user_message(
        self,
        session_id: str,
        message: str,
    ):
        self.memory.add_message(
            session_id=session_id,
            role="user",
            message=message,
        )

    def save_ai_message(
        self,
        session_id: str,
        message: str,
    ):
        self.memory.add_message(
            session_id=session_id,
            role="assistant",
            message=message,
        )

    def get_memory(
        self,
        session_id: str,
    ):
        return self.memory.get_conversation(session_id)

    def clear_memory(
        self,
        session_id: str,
    ):
        self.memory.clear_conversation(session_id)
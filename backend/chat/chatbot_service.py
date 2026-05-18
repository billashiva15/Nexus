from backend.chat.context_builder import ContextBuilder
from backend.chat.conversation_manager import ConversationManager
from backend.chat.intent_detector import IntentDetector
from backend.chat.prompt_manager import PromptManager
from backend.chat.response_formatter import ResponseFormatter
from backend.chat.safety_filter import SafetyFilter

from backend.llm.groq_client import GroqLLMClient


class ChatbotService:
    """
    Main AI chatbot service.
    """

    def __init__(self):
        self.context_builder = ContextBuilder()
        self.conversation_manager = ConversationManager()
        self.intent_detector = IntentDetector()
        self.prompt_manager = PromptManager()
        self.response_formatter = ResponseFormatter()
        self.safety_filter = SafetyFilter()

        self.llm = GroqLLMClient()

    def chat(
        self,
        message: str,
        user_role: str = "CEO",
        session_id: str = "default-session",
    ):
        if not self.safety_filter.is_safe(message):
            return self.response_formatter.format_response(
                response=self.safety_filter.safety_message(),
                intent="blocked",
            )

        self.conversation_manager.save_user_message(
            session_id=session_id,
            message=message,
        )

        memory_context = self.conversation_manager.get_memory(
            session_id=session_id
        )

        intent = self.intent_detector.detect_intent(
            message
        )

        system_prompt = self.prompt_manager.get_system_prompt()

        context_prompt = self.context_builder.build_context(
            user_role=user_role,
            user_message=message,
            memory_context=memory_context,
        )

        final_prompt = f"""
Intent:
{intent}

Context:
{context_prompt}
"""

        llm_response = self.llm.generate(
            system_prompt=system_prompt,
            user_prompt=final_prompt,
        )

        self.conversation_manager.save_ai_message(
            session_id=session_id,
            message=llm_response,
        )

        return self.response_formatter.format_response(
            response=llm_response,
            intent=intent,
            metadata={
                "session_id": session_id,
                "user_role": user_role,
            },
        )
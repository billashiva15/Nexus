from typing import Dict


class MemoryPolicy:
    """
    Controls what should and should not be stored.
    """

    SENSITIVE_TERMS = [
        "password",
        "api key",
        "secret key",
        "credit card",
        "bank account",
        "otp",
        "cvv",
    ]

    STOREABLE_INTENTS = [
        "business_preference",
        "dashboard_preference",
        "workflow_preference",
        "user_instruction",
        "conversation_summary",
    ]

    def is_sensitive(
        self,
        text: str,
    ) -> bool:
        query = text.lower()

        return any(
            term in query
            for term in self.SENSITIVE_TERMS
        )

    def can_store(
        self,
        memory_type: str,
        content: str,
    ) -> Dict:
        if self.is_sensitive(content):
            return {
                "allowed": False,
                "reason": "Sensitive content should not be stored.",
            }

        if memory_type not in self.STOREABLE_INTENTS:
            return {
                "allowed": False,
                "reason": "Memory type is not allowed for long-term storage.",
            }

        return {
            "allowed": True,
            "reason": "Memory can be stored.",
        }
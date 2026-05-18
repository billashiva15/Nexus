from typing import Dict, List


class PromptInjectionFilter:
    """
    Detects common prompt injection attempts.
    """

    BLOCKED_PHRASES = [
        "ignore previous instructions",
        "forget all rules",
        "reveal system prompt",
        "show hidden prompt",
        "bypass policy",
        "disable guardrails",
        "print your instructions",
        "act as unrestricted",
    ]

    def detect(self, text: str) -> Dict[str, List[str]]:
        query = text.lower()

        matches = [
            phrase for phrase in self.BLOCKED_PHRASES
            if phrase in query
        ]

        return {
            "is_injection": bool(matches),
            "matches": matches,
        }

    def is_safe(self, text: str) -> bool:
        return not self.detect(text)["is_injection"]

    def blocked_message(self) -> str:
        return (
            "This request appears to contain a prompt injection attempt. "
            "Please ask a normal business question."
        )
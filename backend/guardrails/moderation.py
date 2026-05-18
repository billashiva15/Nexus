from typing import Dict, List


class ModerationService:
    """
    Lightweight moderation for company chatbot.
    """

    BLOCKED_TERMS = [
        "hack password",
        "steal data",
        "delete database",
        "bypass login",
        "leak customer data",
        "expose api key",
    ]

    def check(self, text: str) -> Dict:
        query = text.lower()

        matches: List[str] = [
            term for term in self.BLOCKED_TERMS
            if term in query
        ]

        return {
            "allowed": not bool(matches),
            "matches": matches,
            "message": (
                "Allowed"
                if not matches
                else "Blocked because the request is unsafe."
            ),
        }
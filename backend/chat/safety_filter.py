class SafetyFilter:
    """
    Filters unsafe or sensitive content.
    """

    BLOCKED_TERMS = [
        "credit card",
        "password",
        "bank account",
        "secret key",
        "api key",
    ]

    def is_safe(self, message: str) -> bool:
        query = message.lower()

        for term in self.BLOCKED_TERMS:
            if term in query:
                return False

        return True

    def safety_message(self) -> str:
        return (
            "Request blocked due to sensitive or unsafe content."
        )
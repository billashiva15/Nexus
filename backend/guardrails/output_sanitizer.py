from backend.guardrails.pii_detector import PIIDetector


class OutputSanitizer:
    """
    Sanitizes final AI output before sending it to frontend.
    """

    def __init__(self):
        self.pii_detector = PIIDetector()

    def sanitize(self, text: str) -> str:
        return self.pii_detector.mask(text)

    def enforce_business_tone(self, text: str) -> str:
        if not text:
            return "No response generated."

        return text.strip()
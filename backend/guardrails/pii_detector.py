import re
from typing import Dict, List


class PIIDetector:
    """
    Detects and masks personally identifiable information.
    """

    PATTERNS = {
        "email": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
        "phone": r"\b(?:\+91[-\s]?)?[6-9]\d{9}\b",
        "credit_card": r"\b(?:\d[ -]*?){13,16}\b",
        "api_key": r"\b(?:sk|pk|gsk|api)[-_]?[a-zA-Z0-9]{20,}\b",
    }

    def detect(self, text: str) -> Dict[str, List[str]]:
        findings = {}

        for label, pattern in self.PATTERNS.items():
            matches = re.findall(pattern, text)
            if matches:
                findings[label] = matches

        return findings

    def has_pii(self, text: str) -> bool:
        return bool(self.detect(text))

    def mask(self, text: str) -> str:
        masked_text = text

        for label, pattern in self.PATTERNS.items():
            masked_text = re.sub(pattern, f"[MASKED_{label.upper()}]", masked_text)

        return masked_text
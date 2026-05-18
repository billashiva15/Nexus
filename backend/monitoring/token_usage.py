from datetime import datetime
from typing import Dict, List


class TokenUsageTracker:
    """
    Tracks approximate LLM token usage.
    """

    def __init__(self):
        self.records: List[Dict] = []

    def estimate_tokens(
        self,
        text: str,
    ) -> int:
        return int(len(text.split()) * 1.3)

    def record_usage(
        self,
        model_name: str,
        prompt: str,
        response: str,
    ) -> Dict:
        prompt_tokens = self.estimate_tokens(prompt)
        response_tokens = self.estimate_tokens(response)

        total_tokens = prompt_tokens + response_tokens

        record = {
            "model_name": model_name,
            "prompt_tokens": prompt_tokens,
            "response_tokens": response_tokens,
            "total_tokens": total_tokens,
            "timestamp": datetime.utcnow().isoformat(),
        }

        self.records.append(record)

        return record

    def total_usage(self) -> Dict:
        total_prompt = sum(
            record["prompt_tokens"]
            for record in self.records
        )

        total_response = sum(
            record["response_tokens"]
            for record in self.records
        )

        total = sum(
            record["total_tokens"]
            for record in self.records
        )

        return {
            "total_prompt_tokens": total_prompt,
            "total_response_tokens": total_response,
            "total_tokens": total,
            "requests": len(self.records),
        }
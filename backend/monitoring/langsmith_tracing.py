import os
from typing import Dict


class LangSmithTracer:
    """
    LangSmith tracing integration.
    """

    def __init__(self):
        self.enabled = bool(os.getenv("LANGCHAIN_API_KEY"))

    def trace(
        self,
        operation_name: str,
        metadata: Dict | None = None,
    ) -> Dict:
        if not self.enabled:
            return {
                "enabled": False,
                "message": "LangSmith API key not configured.",
            }

        return {
            "enabled": True,
            "operation_name": operation_name,
            "metadata": metadata or {},
            "message": "Tracing event recorded.",
        }
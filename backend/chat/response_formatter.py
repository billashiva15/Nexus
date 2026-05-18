from typing import Dict, Any


class ResponseFormatter:
    """
    Formats AI responses for frontend.
    """

    def format_response(
        self,
        response: str,
        intent: str,
        metadata: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        return {
            "status": "success",
            "intent": intent,
            "response": response,
            "metadata": metadata or {},
        }
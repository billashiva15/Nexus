from datetime import datetime
from typing import Any, Dict, List


class AuditLogTool:
    """
    MCP audit logging tool.
    """

    def __init__(self):
        self.logs: List[Dict[str, Any]] = []

    def log_event(
        self,
        actor: str,
        action: str,
        details: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        event = {
            "actor": actor,
            "action": action,
            "details": details or {},
            "timestamp": datetime.utcnow().isoformat(),
        }

        self.logs.append(event)

        return {
            "logged": True,
            "event": event,
        }

    def list_logs(
        self,
        limit: int = 50,
    ) -> List[Dict[str, Any]]:
        return self.logs[-limit:]
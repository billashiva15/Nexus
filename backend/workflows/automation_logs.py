from datetime import datetime
from typing import Any, Dict, List


class AutomationLogs:
    """
    Stores workflow automation logs.
    """

    def __init__(self):
        self.logs: List[Dict[str, Any]] = []

    def add_log(
        self,
        workflow_name: str,
        action: str,
        status: str,
        triggered_by: str,
        details: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        log = {
            "workflow_name": workflow_name,
            "action": action,
            "status": status,
            "triggered_by": triggered_by,
            "details": details or {},
            "timestamp": datetime.utcnow().isoformat(),
        }

        self.logs.append(log)

        return log

    def get_logs(
        self,
        limit: int = 100,
    ) -> List[Dict[str, Any]]:
        return self.logs[-limit:]
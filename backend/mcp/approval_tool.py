from datetime import datetime
from typing import Any, Dict
from uuid import uuid4


class ApprovalTool:
    """
    MCP approval tool for safe automation.
    """

    def __init__(self):
        self.approvals: Dict[str, Dict[str, Any]] = {}

    def create_approval(
        self,
        title: str,
        description: str,
        requested_by: str,
        approval_required_from: str = "CEO",
        risk_level: str = "medium",
    ) -> Dict[str, Any]:
        approval_id = str(uuid4())

        approval = {
            "approval_id": approval_id,
            "title": title,
            "description": description,
            "requested_by": requested_by,
            "approval_required_from": approval_required_from,
            "risk_level": risk_level,
            "status": "pending",
            "created_at": datetime.utcnow().isoformat(),
        }

        self.approvals[approval_id] = approval

        return approval

    def decide_approval(
        self,
        approval_id: str,
        decision: str,
        approved_by: str,
        comment: str | None = None,
    ) -> Dict[str, Any]:
        approval = self.approvals.get(approval_id)

        if not approval:
            return {
                "status": "error",
                "message": "Approval not found.",
            }

        approval["status"] = decision.lower()
        approval["approved_by"] = approved_by
        approval["comment"] = comment
        approval["updated_at"] = datetime.utcnow().isoformat()

        return approval
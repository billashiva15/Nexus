from datetime import datetime
from uuid import uuid4
from typing import Dict


class ApprovalService:
    """
    Handles workflow approvals.
    """

    def __init__(self):
        self.approvals = {}

    def create_approval(
        self,
        title: str,
        description: str,
        requested_by: str,
        approver_role: str = "CEO",
        risk_level: str = "medium",
    ) -> Dict:
        approval_id = str(uuid4())

        approval = {
            "approval_id": approval_id,
            "title": title,
            "description": description,
            "requested_by": requested_by,
            "approver_role": approver_role,
            "risk_level": risk_level,
            "status": "pending",
            "created_at": datetime.utcnow().isoformat(),
        }

        self.approvals[approval_id] = approval

        return approval

    def approve(
        self,
        approval_id: str,
        approved_by: str,
    ) -> Dict:
        approval = self.approvals.get(approval_id)

        if not approval:
            return {
                "status": "error",
                "message": "Approval not found.",
            }

        approval["status"] = "approved"
        approval["approved_by"] = approved_by
        approval["updated_at"] = datetime.utcnow().isoformat()

        return approval

    def reject(
        self,
        approval_id: str,
        rejected_by: str,
        reason: str,
    ) -> Dict:
        approval = self.approvals.get(approval_id)

        if not approval:
            return {
                "status": "error",
                "message": "Approval not found.",
            }

        approval["status"] = "rejected"
        approval["rejected_by"] = rejected_by
        approval["reason"] = reason
        approval["updated_at"] = datetime.utcnow().isoformat()

        return approval
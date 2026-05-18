from datetime import datetime
from uuid import uuid4


class ApprovalNode:
    """
    Handles workflow approval generation.
    """

    def create_approval(
        self,
        title: str,
        requested_by: str,
        risk_level: str,
    ):
        return {
            "approval_id": str(uuid4()),
            "title": title,
            "requested_by": requested_by,
            "risk_level": risk_level,
            "status": "pending",
            "created_at": datetime.utcnow().isoformat(),
        }
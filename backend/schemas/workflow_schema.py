from typing import Optional
from pydantic import BaseModel


class WorkflowRequest(BaseModel):
    title: str
    description: str
    requested_by: str
    department: str
    risk_level: str = "medium"
    approval_required: bool = True


class WorkflowDecision(BaseModel):
    workflow_id: str
    decision: str
    decided_by: str
    comment: Optional[str] = None


class ApprovalRequest(BaseModel):
    title: str
    description: str
    requested_by: str
    approval_required_from: str = "CEO"
    risk_level: str = "medium"
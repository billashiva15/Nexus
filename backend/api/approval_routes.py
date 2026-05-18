from datetime import datetime
from uuid import uuid4

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.dependencies import get_db
from backend.models.approval import Approval
from backend.models.workflow import Workflow

router = APIRouter(prefix="/approvals", tags=["Approvals"])


class ApprovalRequest(BaseModel):
    title: str
    description: str
    requested_by: str
    approval_required_from: str = "CEO"
    risk_level: str = "medium"
    workflow_id: str | None = None


class ApprovalDecision(BaseModel):
    approval_id: str
    decision: str
    approved_by: str
    comment: str | None = None


@router.post("/request")
def create_approval_request(
    request: ApprovalRequest,
    db: Session = Depends(get_db),
):
    approval_id = str(uuid4())
    now = datetime.utcnow().isoformat()

    approval = Approval(
        approval_id=approval_id,
        workflow_id=request.workflow_id,
        title=request.title,
        description=request.description,
        requested_by=request.requested_by,
        approval_required_from=request.approval_required_from,
        risk_level=request.risk_level,
        status="pending",
        created_at=now,
    )

    db.add(approval)

    if request.workflow_id:
        workflow = (
            db.query(Workflow)
            .filter(Workflow.workflow_id == request.workflow_id)
            .first()
        )

        if workflow:
            workflow.approval_id = approval_id
            workflow.status = "pending_approval"

    db.commit()
    db.refresh(approval)

    return {
        "status": "success",
        "message": "Approval request created successfully.",
        "approval": approval.to_dict(),
    }


@router.get("/")
def list_approvals(
    db: Session = Depends(get_db),
):
    approvals = db.query(Approval).order_by(Approval.id.desc()).all()

    return {
        "status": "success",
        "total": len(approvals),
        "approvals": [approval.to_dict() for approval in approvals],
    }


@router.post("/decision")
def approval_decision(
    decision: ApprovalDecision,
    db: Session = Depends(get_db),
):
    approval = (
        db.query(Approval)
        .filter(Approval.approval_id == decision.approval_id)
        .first()
    )

    if not approval:
        return {
            "status": "error",
            "message": "Approval request not found.",
        }

    normalized_decision = decision.decision.lower()

    if normalized_decision not in ["approved", "rejected"]:
        return {
            "status": "error",
            "message": "Decision must be either 'approved' or 'rejected'.",
        }

    now = datetime.utcnow().isoformat()

    approval.status = normalized_decision
    approval.decision = normalized_decision
    approval.approved_by = decision.approved_by
    approval.comment = decision.comment
    approval.updated_at = now

    linked_workflow = None

    if approval.workflow_id:
        workflow = (
            db.query(Workflow)
            .filter(Workflow.workflow_id == approval.workflow_id)
            .first()
        )

        if workflow:
            if normalized_decision == "approved":
                workflow.status = "approved"
                workflow.approved_at = now
            else:
                workflow.status = "rejected"

            linked_workflow = workflow

    db.commit()
    db.refresh(approval)

    if linked_workflow:
        db.refresh(linked_workflow)

    return {
        "status": "success",
        "message": f"Approval {normalized_decision} successfully.",
        "approval": approval.to_dict(),
        "workflow": linked_workflow.to_dict() if linked_workflow else None,
    }
from datetime import datetime
from uuid import uuid4

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.dependencies import get_db
from backend.models.approval import Approval
from backend.models.workflow import Workflow

router = APIRouter(prefix="/workflows", tags=["Workflows"])


class WorkflowRequest(BaseModel):
    title: str
    description: str
    requested_by: str
    department: str
    risk_level: str = "medium"
    approval_required: bool = True


@router.post("/request")
def create_workflow_request(
    request: WorkflowRequest,
    db: Session = Depends(get_db),
):
    workflow_id = str(uuid4())
    now = datetime.utcnow().isoformat()

    workflow = Workflow(
        workflow_id=workflow_id,
        title=request.title,
        description=request.description,
        requested_by=request.requested_by,
        department=request.department,
        risk_level=request.risk_level,
        approval_required=request.approval_required,
        status="pending_approval" if request.approval_required else "ready_to_execute",
        created_at=now,
    )

    db.add(workflow)
    db.commit()
    db.refresh(workflow)

    approval_data = None

    if request.approval_required:
        approval_id = str(uuid4())

        approval = Approval(
            approval_id=approval_id,
            workflow_id=workflow.workflow_id,
            title=f"Approval required: {request.title}",
            description=request.description,
            requested_by=request.requested_by,
            approval_required_from="CEO",
            risk_level=request.risk_level,
            status="pending",
            created_at=now,
        )

        db.add(approval)

        workflow.approval_id = approval_id

        db.commit()
        db.refresh(workflow)
        db.refresh(approval)

        approval_data = approval.to_dict()

    return {
        "status": "success",
        "message": "Workflow request created successfully.",
        "workflow": workflow.to_dict(),
        "approval": approval_data,
    }


@router.get("/")
def list_workflows(
    db: Session = Depends(get_db),
):
    workflows = db.query(Workflow).order_by(Workflow.id.desc()).all()

    return {
        "status": "success",
        "total": len(workflows),
        "workflows": [workflow.to_dict() for workflow in workflows],
    }


@router.post("/{workflow_id}/execute")
def execute_workflow(
    workflow_id: str,
    db: Session = Depends(get_db),
):
    workflow = (
        db.query(Workflow)
        .filter(Workflow.workflow_id == workflow_id)
        .first()
    )

    if not workflow:
        return {
            "status": "error",
            "message": "Workflow not found.",
        }

    if workflow.approval_required:
        approval = (
            db.query(Approval)
            .filter(Approval.workflow_id == workflow.workflow_id)
            .first()
        )

        if not approval:
            return {
                "status": "blocked",
                "message": "Workflow requires approval, but approval request was not found.",
                "workflow": workflow.to_dict(),
            }

        if approval.status != "approved":
            return {
                "status": "blocked",
                "message": "Workflow requires approval before execution.",
                "workflow": workflow.to_dict(),
                "approval": approval.to_dict(),
            }

        workflow.status = "approved"

    workflow.status = "executed"
    workflow.executed_at = datetime.utcnow().isoformat()

    db.commit()
    db.refresh(workflow)

    return {
        "status": "success",
        "message": "Workflow executed successfully.",
        "workflow": workflow.to_dict(),
    }
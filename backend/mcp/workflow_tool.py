from datetime import datetime
from typing import Any, Dict
from uuid import uuid4


class WorkflowTool:
    """
    MCP tool for workflow creation and execution.
    """

    def __init__(self):
        self.workflows: Dict[str, Dict[str, Any]] = {}

    def create_workflow(
        self,
        title: str,
        description: str,
        requested_by: str,
        risk_level: str = "medium",
        approval_required: bool = True,
    ) -> Dict[str, Any]:
        workflow_id = str(uuid4())

        workflow = {
            "workflow_id": workflow_id,
            "title": title,
            "description": description,
            "requested_by": requested_by,
            "risk_level": risk_level,
            "approval_required": approval_required,
            "status": "pending_approval" if approval_required else "ready",
            "created_at": datetime.utcnow().isoformat(),
        }

        self.workflows[workflow_id] = workflow

        return workflow

    def execute_workflow(
        self,
        workflow_id: str,
    ) -> Dict[str, Any]:
        workflow = self.workflows.get(workflow_id)

        if not workflow:
            return {
                "status": "error",
                "message": "Workflow not found.",
            }

        if workflow["approval_required"] and workflow["status"] != "approved":
            return {
                "status": "blocked",
                "message": "Workflow requires approval before execution.",
                "workflow": workflow,
            }

        workflow["status"] = "executed"
        workflow["executed_at"] = datetime.utcnow().isoformat()

        return workflow
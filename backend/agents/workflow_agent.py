from typing import Any, Dict
from backend.agents.base_agent import BaseAgent


class WorkflowAgent(BaseAgent):
    name = "Workflow Agent"
    role = "Workflow Automation and Approval Agent"
    goal = "Automate company operations securely with approval systems."

    def run(self, query: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        insights = [
            "Received workflow automation request from business agent.",
            "Checked whether approval is required.",
            "Prepared audit log structure for safe execution.",
        ]

        recommendations = [
            "Send high-risk workflows to CEO or manager approval.",
            "Execute only approved automations.",
            "Maintain logs for every workflow decision.",
        ]

        workflow_request = {
            "type": "workflow_approval",
            "title": "Review pending automation request",
            "requested_by": self.name,
            "requires_approval_from": "Authorized Manager or CEO",
        }

        return self.build_response(
            query=query,
            insights=insights,
            recommendations=recommendations,
            approval_required=True,
            risk_level="high",
            workflow_request=workflow_request,
        )
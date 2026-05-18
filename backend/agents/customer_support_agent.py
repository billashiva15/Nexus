from typing import Any, Dict
from backend.agents.base_agent import BaseAgent


class CustomerSupportAgent(BaseAgent):
    name = "Customer Support Agent"
    role = "Customer Assistance Agent"
    goal = "Provide fast and intelligent customer support."

    def run(self, query: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        insights = [
            "Classified customer issue using FAQ, policy documents, and review history.",
            "Detected whether the issue can be answered automatically or needs escalation.",
            "Prepared support response using company knowledge base.",
        ]

        recommendations = [
            "Answer simple queries automatically using RAG.",
            "Create ticket for unresolved or emotional complaints.",
            "Escalate critical complaints to human support team.",
        ]

        workflow_request = {
            "type": "support_ticket",
            "title": "Create customer support ticket",
            "requested_by": self.name,
            "requires_approval_from": "Support Manager",
        }

        return self.build_response(
            query=query,
            insights=insights,
            recommendations=recommendations,
            approval_required=False,
            risk_level="medium",
            workflow_request=workflow_request,
        )
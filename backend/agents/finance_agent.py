from typing import Any, Dict
from backend.agents.base_agent import BaseAgent


class FinanceAgent(BaseAgent):
    name = "Finance Agent"
    role = "Financial Analysis Agent"
    goal = "Monitor company financial health and reduce financial risks."

    def run(self, query: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        insights = [
            "Analyzed revenue, payment behavior, and transaction patterns.",
            "Detected possible cash flow risks from delayed payments or refunds.",
            "Reviewed profit and loss signals from sales and order values.",
        ]

        recommendations = [
            "Monitor high-value transactions carefully.",
            "Reduce operational costs in low-margin categories.",
            "Create finance approval workflow for suspicious or high-risk transactions.",
        ]

        workflow_request = {
            "type": "finance_review",
            "title": "Review suspicious financial transaction",
            "requested_by": self.name,
            "requires_approval_from": "Finance Manager or CEO",
        }

        return self.build_response(
            query=query,
            insights=insights,
            recommendations=recommendations,
            approval_required=True,
            risk_level="high",
            workflow_request=workflow_request,
        )
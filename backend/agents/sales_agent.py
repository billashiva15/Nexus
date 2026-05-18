from typing import Any, Dict
from backend.agents.base_agent import BaseAgent


class SalesAgent(BaseAgent):
    name = "Sales Agent"
    role = "Sales Intelligence Agent"
    goal = "Increase revenue and optimize sales performance."

    def run(self, query: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        insights = [
            "Analyzed daily and monthly sales trends.",
            "Detected best-selling and low-performing product categories.",
            "Found possible revenue opportunities through discount and bundle strategies.",
        ]

        recommendations = [
            "Promote best-selling products on the dashboard and customer app.",
            "Create bundle offers for low-performing products.",
            "Monitor sales decline alerts every day.",
        ]

        workflow_request = {
            "type": "sales_campaign",
            "title": "Create discount campaign for low-performing products",
            "requested_by": self.name,
            "requires_approval_from": "Sales Manager or CEO",
        }

        return self.build_response(
            query=query,
            insights=insights,
            recommendations=recommendations,
            approval_required=True,
            risk_level="medium",
            workflow_request=workflow_request,
        )
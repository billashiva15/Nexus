from typing import Any, Dict
from backend.agents.base_agent import BaseAgent


class CRMAgent(BaseAgent):
    name = "CRM Agent"
    role = "Customer Relationship Manager"
    goal = "Improve customer engagement, retention, and customer lifetime value."

    def run(self, query: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        insights = [
            "Analyzed customer purchase history, review behavior, and repeat purchase patterns.",
            "Identified loyal customers and inactive customers.",
            "Detected possible churn risk based on low review scores and long inactivity.",
        ]

        recommendations = [
            "Send personalized offers to inactive customers.",
            "Reward loyal customers with coupons or free delivery.",
            "Escalate low-review customers to support for retention follow-up.",
        ]

        return self.build_response(
            query=query,
            insights=insights,
            recommendations=recommendations,
            approval_required=False,
            risk_level="low",
        )
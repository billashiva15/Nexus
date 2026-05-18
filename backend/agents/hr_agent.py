from typing import Any, Dict
from backend.agents.base_agent import BaseAgent


class HRAgent(BaseAgent):
    name = "HR Agent"
    role = "Human Resource Management Agent"
    goal = "Improve workforce productivity and employee management."

    def run(self, query: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        insights = [
            "HR data is demo-based because the Olist dataset does not contain employee records.",
            "Monitored workload balance, leave requests, and productivity indicators.",
            "Detected possible employee attrition risk from workload imbalance.",
        ]

        recommendations = [
            "Use demo HR data for hackathon prototype.",
            "Add real employee attendance and performance data in production.",
            "Recommend training programs for teams with repeated workflow delays.",
        ]

        return self.build_response(
            query=query,
            insights=insights,
            recommendations=recommendations,
            approval_required=False,
            risk_level="low",
        )
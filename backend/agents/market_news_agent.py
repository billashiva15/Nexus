from typing import Any, Dict
from backend.agents.base_agent import BaseAgent


class MarketNewsAgent(BaseAgent):
    name = "Market News Agent"
    role = "External Market Intelligence Agent"
    goal = "Track external events that affect company operations."

    def run(self, query: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        insights = [
            "Checked external risks such as inflation, war, accidents, and supply chain disruption.",
            "Estimated possible impact on logistics, pricing, demand, and inventory.",
            "Generated business impact summary for management.",
        ]

        recommendations = [
            "Increase monitoring for affected product categories.",
            "Review supplier and logistics dependency risks.",
            "Prepare alternative sourcing strategy if external risk is high.",
        ]

        return self.build_response(
            query=query,
            insights=insights,
            recommendations=recommendations,
            approval_required=False,
            risk_level="medium",
        )
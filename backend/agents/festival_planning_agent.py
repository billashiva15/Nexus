from typing import Any, Dict
from backend.agents.base_agent import BaseAgent


class FestivalPlanningAgent(BaseAgent):
    name = "Festival Planning Agent"
    role = "Seasonal Business Planning Agent"
    goal = "Prepare the company for festival and seasonal demand."

    def run(self, query: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        insights = [
            "Tracked upcoming festivals such as Diwali, Ramzan, Christmas, and New Year.",
            "Estimated seasonal demand increase for selected products.",
            "Identified marketing and inventory preparation opportunities.",
        ]

        recommendations = [
            "Start festival campaign planning 30 days before major festivals.",
            "Increase inventory for high-demand categories before the season.",
            "Create personalized festival offers for loyal and inactive customers.",
        ]

        workflow_request = {
            "type": "festival_campaign",
            "title": "Prepare festival sales and inventory campaign",
            "requested_by": self.name,
            "requires_approval_from": "CEO or Marketing Manager",
        }

        return self.build_response(
            query=query,
            insights=insights,
            recommendations=recommendations,
            approval_required=True,
            risk_level="medium",
            workflow_request=workflow_request,
        )
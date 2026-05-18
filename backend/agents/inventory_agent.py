from typing import Any, Dict
from backend.agents.base_agent import BaseAgent


class InventoryAgent(BaseAgent):
    name = "Inventory Agent"
    role = "Inventory Management Agent"
    goal = "Prevent stock shortages and reduce overstock problems."

    def run(self, query: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        insights = [
            "Tracked product demand using order item history.",
            "Detected products with possible shortage risk.",
            "Identified slow-moving categories that may cause overstock.",
        ]

        recommendations = [
            "Increase inventory for fast-moving products.",
            "Reduce purchase quantity for slow-moving products.",
            "Trigger restocking workflow before festival or seasonal demand.",
        ]

        workflow_request = {
            "type": "inventory_restock",
            "title": "Restock high-demand products",
            "requested_by": self.name,
            "requires_approval_from": "Inventory Manager or CEO",
        }

        return self.build_response(
            query=query,
            insights=insights,
            recommendations=recommendations,
            approval_required=True,
            risk_level="high",
            workflow_request=workflow_request,
        )
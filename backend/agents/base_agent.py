from abc import ABC, abstractmethod
from typing import Any, Dict, List


class BaseAgent(ABC):
    name: str = "Base Agent"
    role: str = "Generic Agent"
    goal: str = "Assist business operations"

    def build_response(
        self,
        query: str,
        insights: List[str],
        recommendations: List[str],
        approval_required: bool = False,
        risk_level: str = "low",
        workflow_request: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        return {
            "agent_name": self.name,
            "role": self.role,
            "goal": self.goal,
            "query": query,
            "insights": insights,
            "recommendations": recommendations,
            "approval_required": approval_required,
            "risk_level": risk_level,
            "workflow_request": workflow_request,
            "status": "success",
        }

    @abstractmethod
    def run(self, query: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        pass
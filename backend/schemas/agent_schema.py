from typing import Any, Dict, List, Optional
from pydantic import BaseModel


class AgentRequest(BaseModel):
    query: str
    agent_name: str = "ceo"
    user_role: str = "CEO"


class AgentResponse(BaseModel):
    agent_name: str
    role: str
    goal: str
    query: str
    insights: List[str]
    recommendations: List[str]
    approval_required: bool = False
    risk_level: str = "low"
    workflow_request: Optional[Dict[str, Any]] = None
    status: str = "success"
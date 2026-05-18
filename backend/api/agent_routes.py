from fastapi import APIRouter
from pydantic import BaseModel

from backend.agents.ceo_agent import CEOAgent
from backend.agents.crm_agent import CRMAgent
from backend.agents.sales_agent import SalesAgent
from backend.agents.inventory_agent import InventoryAgent
from backend.agents.finance_agent import FinanceAgent
from backend.agents.hr_agent import HRAgent
from backend.agents.customer_support_agent import CustomerSupportAgent
from backend.agents.market_news_agent import MarketNewsAgent
from backend.agents.festival_planning_agent import FestivalPlanningAgent
from backend.agents.workflow_agent import WorkflowAgent

router = APIRouter(prefix="/agents", tags=["AI Agents"])


class AgentRequest(BaseModel):
    query: str
    agent_name: str = "ceo"
    user_role: str = "CEO"


AGENT_REGISTRY = {
    "ceo": CEOAgent(),
    "crm": CRMAgent(),
    "sales": SalesAgent(),
    "inventory": InventoryAgent(),
    "finance": FinanceAgent(),
    "hr": HRAgent(),
    "support": CustomerSupportAgent(),
    "market_news": MarketNewsAgent(),
    "festival": FestivalPlanningAgent(),
    "workflow": WorkflowAgent(),
}


@router.get("/")
def list_agents():
    return {
        "available_agents": list(AGENT_REGISTRY.keys()),
        "total_agents": len(AGENT_REGISTRY),
    }


@router.post("/run")
def run_agent(request: AgentRequest):
    agent_key = request.agent_name.lower()

    if agent_key not in AGENT_REGISTRY:
        return {
            "status": "error",
            "message": f"Agent '{request.agent_name}' not found.",
            "available_agents": list(AGENT_REGISTRY.keys()),
        }

    agent = AGENT_REGISTRY[agent_key]

    return agent.run(
        query=request.query,
        context={
            "user_role": request.user_role,
        },
    )
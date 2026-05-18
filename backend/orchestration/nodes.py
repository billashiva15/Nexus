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


class AgentNodes:
    """
    LangGraph-style nodes for AI agents.
    """

    def __init__(self):
        self.agents = {
            "ceo_agent": CEOAgent(),
            "crm_agent": CRMAgent(),
            "sales_agent": SalesAgent(),
            "inventory_agent": InventoryAgent(),
            "finance_agent": FinanceAgent(),
            "hr_agent": HRAgent(),
            "customer_support_agent": CustomerSupportAgent(),
            "market_news_agent": MarketNewsAgent(),
            "festival_planning_agent": FestivalPlanningAgent(),
            "workflow_agent": WorkflowAgent(),
        }

    def execute_agent(
        self,
        agent_name: str,
        query: str,
        context: dict | None = None,
    ):
        agent = self.agents.get(agent_name)

        if not agent:
            return {
                "status": "error",
                "message": f"Unknown agent: {agent_name}",
            }

        return agent.run(
            query=query,
            context=context or {},
        )
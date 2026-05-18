from backend.chat.intent_detector import IntentDetector


class AgentRouter:
    """
    Routes query to suitable AI agent.
    """

    def __init__(self):
        self.intent_detector = IntentDetector()

    def route(
        self,
        query: str,
    ) -> str:
        intent = self.intent_detector.detect_intent(query)

        mapping = {
            "sales": "sales_agent",
            "inventory": "inventory_agent",
            "finance": "finance_agent",
            "crm": "crm_agent",
            "festival": "festival_planning_agent",
            "market_news": "market_news_agent",
            "workflow": "workflow_agent",
            "general": "ceo_agent",
        }

        return mapping.get(intent, "ceo_agent")
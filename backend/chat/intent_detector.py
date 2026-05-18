class IntentDetector:
    """
    Detects user business intent.
    """

    def detect_intent(self, message: str) -> str:
        query = message.lower()

        if any(word in query for word in ["sales", "revenue", "profit"]):
            return "sales"

        if any(word in query for word in ["inventory", "stock", "restock"]):
            return "inventory"

        if any(word in query for word in ["finance", "payment", "cashflow"]):
            return "finance"

        if any(word in query for word in ["customer", "crm", "retention"]):
            return "crm"

        if any(word in query for word in ["festival", "diwali", "ramzan"]):
            return "festival"

        if any(word in query for word in ["market", "news", "inflation"]):
            return "market_news"

        if any(word in query for word in ["workflow", "approval", "automation"]):
            return "workflow"

        return "general"
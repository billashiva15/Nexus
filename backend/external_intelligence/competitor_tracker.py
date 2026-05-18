from typing import Dict, List
from backend.external_intelligence.web_news_fetcher import WebNewsFetcher


class CompetitorTracker:
    """
    Tracks competitor activity using external news/search sources.
    """

    def __init__(self):
        self.news_fetcher = WebNewsFetcher()

    def track_competitors(
        self,
        category: str = "ecommerce",
    ) -> Dict:
        competitor_news = self.news_fetcher.fetch_competitor_news(
            company_or_category=category
        )

        insights = []

        for item in competitor_news:
            insights.append(
                {
                    "title": item.get("title"),
                    "summary": item.get("summary"),
                    "risk_level": item.get("risk_level"),
                    "suggested_response": self._suggest_response(item),
                }
            )

        return {
            "category": category,
            "total_competitor_signals": len(insights),
            "insights": insights,
        }

    def _suggest_response(
        self,
        item: Dict,
    ) -> str:
        text = f"{item.get('title', '')} {item.get('summary', '')}".lower()

        if "discount" in text:
            return "Compare pricing and prepare limited-time offers for selected products."

        if "delivery" in text:
            return "Improve logistics communication and highlight faster delivery products."

        return "Monitor competitor action and prepare marketing response if impact increases."
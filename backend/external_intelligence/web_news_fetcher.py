from datetime import datetime
from typing import List, Dict


class WebNewsFetcher:
    """
    Demo news fetcher for hackathon prototype.

    In production, connect this with:
    - NewsAPI
    - SerpAPI
    - Tavily
    - Google Custom Search
    - RSS feeds
    """

    def fetch_market_news(
        self,
        query: str = "ecommerce market trends",
        limit: int = 5,
    ) -> List[Dict]:
        demo_news = [
            {
                "title": "E-commerce demand increases during seasonal sale periods",
                "source": "Demo Market Feed",
                "category": "market_trend",
                "summary": "Online retail platforms usually see increased order volume during festivals and discount seasons.",
                "published_at": datetime.utcnow().isoformat(),
                "risk_level": "low",
            },
            {
                "title": "Fuel price changes may affect logistics costs",
                "source": "Demo Logistics Feed",
                "category": "logistics",
                "summary": "Rising fuel prices can increase delivery and freight costs for e-commerce businesses.",
                "published_at": datetime.utcnow().isoformat(),
                "risk_level": "medium",
            },
            {
                "title": "Supply chain delays may affect product availability",
                "source": "Demo Supply Chain Feed",
                "category": "supply_chain",
                "summary": "Import delays and supplier issues can create shortage risk for fast-moving products.",
                "published_at": datetime.utcnow().isoformat(),
                "risk_level": "high",
            },
        ]

        return demo_news[:limit]

    def fetch_competitor_news(
        self,
        company_or_category: str,
        limit: int = 5,
    ) -> List[Dict]:
        return [
            {
                "title": f"Competitors increasing discounts in {company_or_category}",
                "source": "Demo Competitor Feed",
                "summary": "Competitors may be using discount campaigns to capture seasonal demand.",
                "published_at": datetime.utcnow().isoformat(),
                "risk_level": "medium",
            }
        ][:limit]
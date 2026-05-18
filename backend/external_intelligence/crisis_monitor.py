from typing import List, Dict


class CrisisMonitor:
    """
    Detects external risks that may affect business operations.
    """

    CRISIS_KEYWORDS = {
        "war": "high",
        "conflict": "high",
        "accident": "medium",
        "strike": "medium",
        "inflation": "medium",
        "fuel price": "medium",
        "flood": "high",
        "cyclone": "high",
        "supply chain": "high",
        "port delay": "high",
    }

    def detect_crisis_events(
        self,
        news_items: List[Dict],
    ) -> List[Dict]:
        crisis_events = []

        for news in news_items:
            text = f"{news.get('title', '')} {news.get('summary', '')}".lower()

            for keyword, risk_level in self.CRISIS_KEYWORDS.items():
                if keyword in text:
                    crisis_events.append(
                        {
                            "title": news.get("title"),
                            "matched_keyword": keyword,
                            "risk_level": risk_level,
                            "summary": news.get("summary"),
                            "source": news.get("source"),
                        }
                    )

        return crisis_events

    def crisis_summary(
        self,
        news_items: List[Dict],
    ) -> Dict:
        events = self.detect_crisis_events(news_items)

        return {
            "total_crisis_events": len(events),
            "events": events,
            "overall_risk": self._overall_risk(events),
        }

    def _overall_risk(
        self,
        events: List[Dict],
    ) -> str:
        if any(event["risk_level"] == "high" for event in events):
            return "high"

        if any(event["risk_level"] == "medium" for event in events):
            return "medium"

        return "low"
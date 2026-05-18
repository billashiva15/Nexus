from datetime import datetime
from typing import Dict, List


class WebSearchTool:
    """
    Demo web search MCP tool.

    Replace with Tavily, SerpAPI, NewsAPI, or Google Custom Search in production.
    """

    def search(
        self,
        query: str,
        limit: int = 5,
    ) -> List[Dict]:
        return [
            {
                "title": f"Market intelligence result for: {query}",
                "source": "Demo Web Search",
                "summary": "This is a simulated external intelligence result for hackathon prototype.",
                "url": "https://example.com",
                "published_at": datetime.utcnow().isoformat(),
            }
            for _ in range(limit)
        ]
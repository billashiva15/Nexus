from typing import Dict, List
from backend.external_intelligence.festival_calendar import FestivalCalendar


class SeasonalStrategy:
    """
    Creates festival-based sales, inventory, and CRM strategy.
    """

    def __init__(self):
        self.calendar = FestivalCalendar()

    def generate_strategy(
        self,
        product_categories: List[str] | None = None,
    ) -> Dict:
        festivals = self.calendar.upcoming_festivals()
        product_categories = product_categories or []

        strategies = []

        for festival in festivals[:3]:
            matched_categories = self._match_categories(
                product_categories=product_categories,
                festival_focus=festival["business_focus"],
            )

            strategies.append(
                {
                    "festival": festival["name"],
                    "date": festival["date"],
                    "demand_impact": festival["demand_impact"],
                    "recommended_categories": matched_categories or festival["business_focus"],
                    "sales_strategy": [
                        "Launch festival campaign 30 days before festival.",
                        "Create personalized offers for loyal and inactive customers.",
                        "Bundle high-demand and low-performing products.",
                    ],
                    "inventory_strategy": [
                        "Increase safety stock for festival-focused categories.",
                        "Prepare restocking workflow for high-demand products.",
                        "Coordinate with sellers and logistics teams early.",
                    ],
                    "crm_strategy": [
                        "Send targeted offers to loyal customers.",
                        "Retarget inactive customers with festival coupons.",
                        "Use customer review history for personalized recommendations.",
                    ],
                }
            )

        return {
            "total_strategies": len(strategies),
            "strategies": strategies,
        }

    def _match_categories(
        self,
        product_categories: List[str],
        festival_focus: List[str],
    ) -> List[str]:
        matched = []

        for category in product_categories:
            for focus in festival_focus:
                if focus.lower() in category.lower():
                    matched.append(category)

        return list(set(matched))
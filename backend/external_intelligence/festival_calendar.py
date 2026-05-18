from datetime import date
from typing import List, Dict


class FestivalCalendar:
    """
    Simple Indian + global festival calendar for seasonal business planning.
    """

    def upcoming_festivals(
        self,
        year: int | None = None,
    ) -> List[Dict]:
        current_year = year or date.today().year

        festivals = [
            {
                "name": "Ramzan / Eid Season",
                "date": f"{current_year}-04-10",
                "business_focus": ["fashion", "food", "gifts", "beauty"],
                "demand_impact": "high",
            },
            {
                "name": "Independence Day Sale",
                "date": f"{current_year}-08-15",
                "business_focus": ["electronics", "fashion", "home"],
                "demand_impact": "medium",
            },
            {
                "name": "Dussehra",
                "date": f"{current_year}-10-12",
                "business_focus": ["fashion", "home", "gifts"],
                "demand_impact": "high",
            },
            {
                "name": "Diwali",
                "date": f"{current_year}-11-01",
                "business_focus": ["electronics", "fashion", "home decor", "gifts"],
                "demand_impact": "very_high",
            },
            {
                "name": "Christmas",
                "date": f"{current_year}-12-25",
                "business_focus": ["gifts", "fashion", "toys", "home decor"],
                "demand_impact": "high",
            },
            {
                "name": "New Year Sale",
                "date": f"{current_year}-12-31",
                "business_focus": ["fashion", "electronics", "gifts"],
                "demand_impact": "high",
            },
        ]

        today = date.today()

        upcoming = [
            festival
            for festival in festivals
            if date.fromisoformat(festival["date"]) >= today
        ]

        return upcoming

    def next_festival(
        self,
    ) -> Dict | None:
        festivals = self.upcoming_festivals()

        if not festivals:
            return None

        return festivals[0]
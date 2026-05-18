from typing import Dict, List


class MarketImpactAnalyzer:
    """
    Converts external news/crisis signals into business impact.
    """

    def analyze_impact(
        self,
        crisis_events: List[Dict],
    ) -> Dict:
        if not crisis_events:
            return {
                "impact_level": "low",
                "affected_departments": [],
                "business_impact": "No major external risk detected.",
                "recommended_actions": [
                    "Continue normal monitoring.",
                ],
            }

        affected_departments = set()
        recommended_actions = []

        for event in crisis_events:
            keyword = event.get("matched_keyword", "")

            if keyword in ["fuel price", "strike", "port delay", "supply chain"]:
                affected_departments.update(["Inventory", "Logistics", "Finance"])
                recommended_actions.extend(
                    [
                        "Review supplier dependency.",
                        "Increase safety stock for fast-moving products.",
                        "Monitor freight and delivery costs.",
                    ]
                )

            if keyword in ["war", "conflict", "inflation"]:
                affected_departments.update(["Finance", "Sales", "Inventory"])
                recommended_actions.extend(
                    [
                        "Review pricing strategy.",
                        "Prepare cost optimization plan.",
                        "Monitor demand changes by category.",
                    ]
                )

            if keyword in ["flood", "cyclone", "accident"]:
                affected_departments.update(["Logistics", "Customer Support"])
                recommended_actions.extend(
                    [
                        "Notify customers about possible delivery delays.",
                        "Prepare support escalation workflow.",
                    ]
                )

        high_risk = any(event.get("risk_level") == "high" for event in crisis_events)

        return {
            "impact_level": "high" if high_risk else "medium",
            "affected_departments": sorted(list(affected_departments)),
            "business_impact": "External events may affect pricing, inventory, logistics, and customer support.",
            "recommended_actions": sorted(list(set(recommended_actions))),
        }
from typing import Dict


class SalesWorkflow:
    """
    Sales workflow automation.
    """

    def analyze_sales_decline(
        self,
        current_sales: float,
        previous_sales: float,
    ) -> Dict:
        decline_percentage = (
            ((previous_sales - current_sales) / previous_sales) * 100
            if previous_sales > 0
            else 0
        )

        risk_level = (
            "high"
            if decline_percentage >= 30
            else "medium"
            if decline_percentage >= 15
            else "low"
        )

        return {
            "current_sales": current_sales,
            "previous_sales": previous_sales,
            "decline_percentage": round(decline_percentage, 2),
            "risk_level": risk_level,
            "recommended_actions": [
                "Launch targeted discount campaign.",
                "Analyze low-performing products.",
                "Send CRM offers to inactive customers.",
            ],
        }

    def generate_discount_strategy(
        self,
        product_category: str,
    ) -> Dict:
        return {
            "category": product_category,
            "strategy": "Bundle high-demand and low-performing products.",
            "discount_range": "10% - 20%",
            "campaign_type": "Festival + CRM Campaign",
        }
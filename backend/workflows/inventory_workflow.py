from typing import Dict


class InventoryWorkflow:
    """
    Inventory automation workflow.
    """

    def detect_low_stock(
        self,
        product_name: str,
        current_stock: int,
        threshold: int = 20,
    ) -> Dict:
        shortage_risk = current_stock <= threshold

        return {
            "product_name": product_name,
            "current_stock": current_stock,
            "threshold": threshold,
            "shortage_risk": shortage_risk,
            "recommended_restock_quantity": (
                threshold * 3 if shortage_risk else 0
            ),
        }

    def auto_restock_recommendation(
        self,
        product_name: str,
        demand_level: str,
    ) -> Dict:
        mapping = {
            "high": 500,
            "medium": 250,
            "low": 100,
        }

        quantity = mapping.get(demand_level, 100)

        return {
            "product_name": product_name,
            "demand_level": demand_level,
            "recommended_order_quantity": quantity,
        }
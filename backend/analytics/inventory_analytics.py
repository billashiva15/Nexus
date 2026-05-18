import pandas as pd


class InventoryAnalytics:
    def __init__(self, inventory_df: pd.DataFrame):
        self.inventory_df = inventory_df.copy()

    def product_demand(self) -> list[dict]:
        required_columns = {"product_id", "order_item_id"}

        if not required_columns.issubset(self.inventory_df.columns):
            return []

        result = (
            self.inventory_df.groupby("product_id")["order_item_id"]
            .count()
            .reset_index(name="demand_count")
            .sort_values("demand_count", ascending=False)
        )

        return result.to_dict(orient="records")

    def high_demand_products(self, limit: int = 10) -> list[dict]:
        demand = self.product_demand()

        return demand[:limit]

    def low_demand_products(self, limit: int = 10) -> list[dict]:
        demand = self.product_demand()

        return demand[-limit:] if demand else []

    def restock_recommendations(self, limit: int = 10) -> list[dict]:
        demand = self.high_demand_products(limit)

        recommendations = []

        for item in demand:
            demand_count = item.get("demand_count", 0)

            recommendations.append(
                {
                    "product_id": item.get("product_id"),
                    "demand_count": demand_count,
                    "recommended_restock_quantity": max(
                        10,
                        int(demand_count * 0.25),
                    ),
                    "priority": "high" if demand_count > 50 else "medium",
                }
            )

        return recommendations

    def inventory_summary(self) -> dict:
        return {
            "high_demand_products": self.high_demand_products(),
            "low_demand_products": self.low_demand_products(),
            "restock_recommendations": self.restock_recommendations(),
        }
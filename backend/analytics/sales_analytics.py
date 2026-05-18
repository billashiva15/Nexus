import pandas as pd


class SalesAnalytics:
    def __init__(self, sales_df: pd.DataFrame):
        self.sales_df = sales_df.copy()

    def total_revenue(self) -> float:
        if "total_price" not in self.sales_df.columns:
            return 0.0

        return round(float(self.sales_df["total_price"].sum()), 2)

    def total_orders(self) -> int:
        if "order_id" not in self.sales_df.columns:
            return 0

        return int(self.sales_df["order_id"].nunique())

    def monthly_sales_trend(self) -> list[dict]:
        if "order_purchase_timestamp" not in self.sales_df.columns:
            return []

        df = self.sales_df.copy()
        df["order_purchase_timestamp"] = pd.to_datetime(
            df["order_purchase_timestamp"],
            errors="coerce",
        )

        df["month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)

        result = (
            df.groupby("month")["total_price"]
            .sum()
            .reset_index()
            .rename(columns={"total_price": "revenue"})
        )

        return result.to_dict(orient="records")

    def top_products(self, limit: int = 10) -> list[dict]:
        required_columns = {"product_category_name", "total_price"}

        if not required_columns.issubset(self.sales_df.columns):
            return []

        result = (
            self.sales_df.groupby("product_category_name")["total_price"]
            .sum()
            .reset_index()
            .sort_values("total_price", ascending=False)
            .head(limit)
            .rename(columns={"total_price": "revenue"})
        )

        return result.to_dict(orient="records")

    def low_performing_products(self, limit: int = 10) -> list[dict]:
        required_columns = {"product_category_name", "total_price"}

        if not required_columns.issubset(self.sales_df.columns):
            return []

        result = (
            self.sales_df.groupby("product_category_name")["total_price"]
            .sum()
            .reset_index()
            .sort_values("total_price", ascending=True)
            .head(limit)
            .rename(columns={"total_price": "revenue"})
        )

        return result.to_dict(orient="records")

    def sales_summary(self) -> dict:
        return {
            "total_revenue": self.total_revenue(),
            "total_orders": self.total_orders(),
            "monthly_sales_trend": self.monthly_sales_trend(),
            "top_products": self.top_products(),
            "low_performing_products": self.low_performing_products(),
        }
import pandas as pd


class CustomerAnalytics:
    def __init__(self, customer_df: pd.DataFrame):
        self.customer_df = customer_df.copy()

    def total_customers(self) -> int:
        if "customer_unique_id" not in self.customer_df.columns:
            return 0

        return int(self.customer_df["customer_unique_id"].nunique())

    def loyal_customers(self, min_orders: int = 3) -> list[dict]:
        required_columns = {"customer_unique_id", "order_id"}

        if not required_columns.issubset(self.customer_df.columns):
            return []

        result = (
            self.customer_df.groupby("customer_unique_id")["order_id"]
            .nunique()
            .reset_index(name="total_orders")
            .query("total_orders >= @min_orders")
            .sort_values("total_orders", ascending=False)
        )

        return result.to_dict(orient="records")

    def inactive_customers(self, inactive_days: int = 180) -> list[dict]:
        required_columns = {"customer_unique_id", "order_purchase_timestamp"}

        if not required_columns.issubset(self.customer_df.columns):
            return []

        df = self.customer_df.copy()
        df["order_purchase_timestamp"] = pd.to_datetime(
            df["order_purchase_timestamp"],
            errors="coerce",
        )

        latest_date = df["order_purchase_timestamp"].max()

        result = (
            df.groupby("customer_unique_id")["order_purchase_timestamp"]
            .max()
            .reset_index(name="last_purchase_date")
        )

        result["inactive_days"] = (
            latest_date - result["last_purchase_date"]
        ).dt.days

        result = result[result["inactive_days"] >= inactive_days]
        result = result.sort_values("inactive_days", ascending=False)

        return result.to_dict(orient="records")

    def churn_risk_customers(self) -> list[dict]:
        required_columns = {
            "customer_unique_id",
            "review_score",
            "order_purchase_timestamp",
        }

        if not required_columns.issubset(self.customer_df.columns):
            return []

        df = self.customer_df.copy()
        df["order_purchase_timestamp"] = pd.to_datetime(
            df["order_purchase_timestamp"],
            errors="coerce",
        )

        latest_date = df["order_purchase_timestamp"].max()

        summary = (
            df.groupby("customer_unique_id")
            .agg(
                avg_review_score=("review_score", "mean"),
                last_purchase_date=("order_purchase_timestamp", "max"),
                total_orders=("order_id", "nunique"),
            )
            .reset_index()
        )

        summary["inactive_days"] = (
            latest_date - summary["last_purchase_date"]
        ).dt.days

        summary["churn_risk_score"] = (
            (summary["inactive_days"] / 365) * 0.6
            + ((5 - summary["avg_review_score"]) / 5) * 0.4
        )

        result = summary.sort_values("churn_risk_score", ascending=False).head(20)

        return result.to_dict(orient="records")

    def customer_summary(self) -> dict:
        return {
            "total_customers": self.total_customers(),
            "loyal_customers": self.loyal_customers(),
            "inactive_customers": self.inactive_customers(),
            "churn_risk_customers": self.churn_risk_customers(),
        }
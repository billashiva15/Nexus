import pandas as pd


class FeatureEngineer:
    def add_sales_features(self, sales_df: pd.DataFrame) -> pd.DataFrame:
        df = sales_df.copy()

        if "order_purchase_timestamp" in df.columns:
            df["order_purchase_timestamp"] = pd.to_datetime(
                df["order_purchase_timestamp"],
                errors="coerce",
            )
            df["order_year"] = df["order_purchase_timestamp"].dt.year
            df["order_month"] = df["order_purchase_timestamp"].dt.month
            df["order_day"] = df["order_purchase_timestamp"].dt.day
            df["order_weekday"] = df["order_purchase_timestamp"].dt.day_name()

        if {"price", "freight_value"}.issubset(df.columns):
            df["total_price"] = df["price"] + df["freight_value"]

        return df

    def add_customer_features(self, customer_df: pd.DataFrame) -> pd.DataFrame:
        df = customer_df.copy()

        if "order_purchase_timestamp" in df.columns:
            df["order_purchase_timestamp"] = pd.to_datetime(
                df["order_purchase_timestamp"],
                errors="coerce",
            )

            latest_date = df["order_purchase_timestamp"].max()

            customer_summary = (
                df.groupby("customer_unique_id")
                .agg(
                    total_orders=("order_id", "nunique"),
                    last_purchase_date=("order_purchase_timestamp", "max"),
                    avg_review_score=("review_score", "mean"),
                )
                .reset_index()
            )

            customer_summary["inactive_days"] = (
                latest_date - customer_summary["last_purchase_date"]
            ).dt.days

            customer_summary["customer_segment"] = customer_summary["total_orders"].apply(
                lambda x: "loyal" if x >= 3 else "regular"
            )

            return customer_summary

        return df

    def add_inventory_features(self, inventory_df: pd.DataFrame) -> pd.DataFrame:
        df = inventory_df.copy()

        if "product_id" in df.columns:
            demand = (
                df.groupby("product_id")
                .size()
                .reset_index(name="demand_count")
            )

            demand["stock_risk"] = demand["demand_count"].apply(
                lambda x: "high" if x >= 50 else "medium" if x >= 20 else "low"
            )

            return demand

        return df

    def apply_features(self, processed_data: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
        if "sales_master" in processed_data:
            processed_data["sales_master"] = self.add_sales_features(
                processed_data["sales_master"]
            )

        if "customer_master" in processed_data:
            processed_data["customer_master"] = self.add_customer_features(
                processed_data["customer_master"]
            )

        if "inventory_master" in processed_data:
            processed_data["inventory_master"] = self.add_inventory_features(
                processed_data["inventory_master"]
            )

        return processed_data
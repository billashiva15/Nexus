import pandas as pd


class FinanceAnalytics:
    def __init__(self, finance_df: pd.DataFrame):
        self.finance_df = finance_df.copy()

    def total_revenue(self) -> float:
        if "payment_value" not in self.finance_df.columns:
            return 0.0

        return round(float(self.finance_df["payment_value"].sum()), 2)

    def payment_type_distribution(self) -> list[dict]:
        required_columns = {"payment_type", "payment_value"}

        if not required_columns.issubset(self.finance_df.columns):
            return []

        result = (
            self.finance_df.groupby("payment_type")["payment_value"]
            .sum()
            .reset_index()
            .sort_values("payment_value", ascending=False)
        )

        return result.to_dict(orient="records")

    def high_value_transactions(self, threshold: float = 1000) -> list[dict]:
        if "payment_value" not in self.finance_df.columns:
            return []

        result = self.finance_df[
            self.finance_df["payment_value"] >= threshold
        ].sort_values("payment_value", ascending=False)

        return result.head(20).to_dict(orient="records")

    def suspicious_transactions(self) -> list[dict]:
        required_columns = {"order_id", "payment_value", "payment_installments"}

        if not required_columns.issubset(self.finance_df.columns):
            return []

        result = self.finance_df[
            (self.finance_df["payment_value"] > 1500)
            | (self.finance_df["payment_installments"] > 10)
        ]

        return result.head(20).to_dict(orient="records")

    def finance_summary(self) -> dict:
        return {
            "total_revenue": self.total_revenue(),
            "payment_type_distribution": self.payment_type_distribution(),
            "high_value_transactions": self.high_value_transactions(),
            "suspicious_transactions": self.suspicious_transactions(),
        }
import pandas as pd
from sklearn.linear_model import LinearRegression


class ForecastingService:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def forecast_monthly_revenue(
        self,
        date_column: str = "order_purchase_timestamp",
        value_column: str = "total_price",
        future_months: int = 3,
    ) -> list[dict]:
        required_columns = {date_column, value_column}

        if not required_columns.issubset(self.df.columns):
            return []

        df = self.df.copy()
        df[date_column] = pd.to_datetime(df[date_column], errors="coerce")
        df = df.dropna(subset=[date_column, value_column])

        monthly = (
            df.groupby(df[date_column].dt.to_period("M"))[value_column]
            .sum()
            .reset_index()
        )

        monthly[date_column] = monthly[date_column].astype(str)

        if len(monthly) < 3:
            return []

        monthly["time_index"] = range(len(monthly))

        x = monthly[["time_index"]]
        y = monthly[value_column]

        model = LinearRegression()
        model.fit(x, y)

        last_index = monthly["time_index"].max()

        forecasts = []

        for step in range(1, future_months + 1):
            future_index = last_index + step
            predicted_value = model.predict([[future_index]])[0]

            forecasts.append(
                {
                    "future_month_index": int(future_index),
                    "predicted_revenue": round(float(predicted_value), 2),
                }
            )

        return forecasts

    def demand_forecast(
        self,
        product_column: str = "product_category_name",
        date_column: str = "order_purchase_timestamp",
        limit: int = 10,
    ) -> list[dict]:
        required_columns = {product_column, date_column}

        if not required_columns.issubset(self.df.columns):
            return []

        df = self.df.copy()
        df[date_column] = pd.to_datetime(df[date_column], errors="coerce")

        result = (
            df.groupby(product_column)
            .size()
            .reset_index(name="demand_count")
            .sort_values("demand_count", ascending=False)
            .head(limit)
        )

        return result.to_dict(orient="records")
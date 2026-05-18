from fastapi import APIRouter
import pandas as pd
from pathlib import Path

from backend.analytics.sales_analytics import SalesAnalytics
from backend.analytics.customer_analytics import CustomerAnalytics
from backend.analytics.inventory_analytics import InventoryAnalytics
from backend.analytics.finance_analytics import FinanceAnalytics
from backend.analytics.forecasting import ForecastingService

router = APIRouter(prefix="/analytics", tags=["Analytics"])

PROCESSED_DATA_PATH = Path("data/processed")


def load_csv(filename: str) -> pd.DataFrame:
    file_path = PROCESSED_DATA_PATH / filename

    if not file_path.exists():
        return pd.DataFrame()

    return pd.read_csv(file_path)


@router.get("/sales")
def sales_analytics():
    df = load_csv("sales_master.csv")
    return SalesAnalytics(df).sales_summary()


@router.get("/customers")
def customer_analytics():
    df = load_csv("customer_master.csv")
    return CustomerAnalytics(df).customer_summary()


@router.get("/inventory")
def inventory_analytics():
    df = load_csv("inventory_master.csv")
    return InventoryAnalytics(df).inventory_summary()


@router.get("/finance")
def finance_analytics():
    df = load_csv("finance_master.csv")
    return FinanceAnalytics(df).finance_summary()


@router.get("/forecast/revenue")
def revenue_forecast():
    df = load_csv("sales_master.csv")
    return {
        "forecast": ForecastingService(df).forecast_monthly_revenue()
    }


@router.get("/forecast/demand")
def demand_forecast():
    df = load_csv("sales_master.csv")
    return {
        "forecast": ForecastingService(df).demand_forecast()
    }
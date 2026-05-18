from typing import Any, Dict, List
from pydantic import BaseModel


class KPICard(BaseModel):
    title: str
    value: Any
    change: str | None = None
    status: str = "normal"


class DashboardResponse(BaseModel):
    dashboard_name: str
    kpis: List[KPICard]
    charts: Dict[str, Any] = {}
    alerts: List[str] = []
    ai_summary: str
from fastapi import APIRouter

router = APIRouter(prefix="/dashboard", tags=["Dashboards"])


@router.get("/ceo")
def ceo_dashboard():
    return {
        "total_revenue": 0,
        "total_orders": 0,
        "active_customers": 0,
        "pending_approvals": 0,
        "risk_alerts": [
            "Inventory shortage risk detected",
            "Sales decline detected in selected category",
            "Customer support complaints need review",
        ],
        "ai_summary": "CEO dashboard connected successfully.",
    }


@router.get("/sales")
def sales_dashboard():
    return {
        "sales_today": 0,
        "monthly_revenue": 0,
        "top_products": [],
        "low_performing_products": [],
        "ai_summary": "Sales dashboard connected successfully.",
    }


@router.get("/inventory")
def inventory_dashboard():
    return {
        "low_stock_products": [],
        "high_demand_products": [],
        "restock_suggestions": [],
        "ai_summary": "Inventory dashboard connected successfully.",
    }


@router.get("/finance")
def finance_dashboard():
    return {
        "total_revenue": 0,
        "payment_distribution": [],
        "suspicious_transactions": [],
        "ai_summary": "Finance dashboard connected successfully.",
    }


@router.get("/crm")
def crm_dashboard():
    return {
        "total_customers": 0,
        "loyal_customers": [],
        "inactive_customers": [],
        "churn_risk_customers": [],
        "ai_summary": "CRM dashboard connected successfully.",
    }


@router.get("/hr")
def hr_dashboard():
    return {
        "note": "HR is demo-based because Olist dataset has no employee data.",
        "attendance_rate": 92,
        "workload_balance": "medium",
        "attrition_risk": "low",
        "ai_summary": "HR dashboard connected successfully.",
    }
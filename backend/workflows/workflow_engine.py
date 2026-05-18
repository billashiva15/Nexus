from backend.workflows.sales_workflow import SalesWorkflow
from backend.workflows.inventory_workflow import InventoryWorkflow
from backend.workflows.finance_workflow import FinanceWorkflow
from backend.workflows.hr_workflow import HRWorkflow
from backend.workflows.support_ticket_workflow import (
    SupportTicketWorkflow,
)
from backend.workflows.approval_service import ApprovalService
from backend.workflows.automation_logs import AutomationLogs


class WorkflowEngine:
    """
    Central workflow execution engine.
    """

    def __init__(self):
        self.sales = SalesWorkflow()
        self.inventory = InventoryWorkflow()
        self.finance = FinanceWorkflow()
        self.hr = HRWorkflow()
        self.support = SupportTicketWorkflow()

        self.approvals = ApprovalService()
        self.logs = AutomationLogs()

    def execute(
        self,
        workflow_name: str,
        payload: dict,
        user_role: str,
    ):
        workflow_name = workflow_name.lower()

        if workflow_name == "sales":
            result = self.sales.analyze_sales_decline(
                current_sales=payload["current_sales"],
                previous_sales=payload["previous_sales"],
            )

        elif workflow_name == "inventory":
            result = self.inventory.detect_low_stock(
                product_name=payload["product_name"],
                current_stock=payload["current_stock"],
            )

        elif workflow_name == "finance":
            result = self.finance.cash_flow_alert(
                revenue=payload["revenue"],
                expenses=payload["expenses"],
            )

        elif workflow_name == "hr":
            result = self.hr.employee_attrition_risk(
                attendance_score=payload["attendance_score"],
                performance_score=payload["performance_score"],
            )

        elif workflow_name == "support":
            result = self.support.classify_ticket(
                issue=payload["issue"],
            )

        else:
            return {
                "status": "error",
                "message": "Unknown workflow.",
            }

        self.logs.add_log(
            workflow_name=workflow_name,
            action="execute",
            status="success",
            triggered_by=user_role,
            details=result,
        )

        return {
            "status": "success",
            "workflow": workflow_name,
            "result": result,
        }
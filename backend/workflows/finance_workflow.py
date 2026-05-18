from typing import Dict


class FinanceWorkflow:
    """
    Finance workflow automation.
    """

    def detect_suspicious_transaction(
        self,
        amount: float,
        threshold: float = 100000,
    ) -> Dict:
        suspicious = amount >= threshold

        return {
            "transaction_amount": amount,
            "threshold": threshold,
            "suspicious": suspicious,
            "risk_level": "high" if suspicious else "low",
        }

    def cash_flow_alert(
        self,
        revenue: float,
        expenses: float,
    ) -> Dict:
        profit = revenue - expenses

        return {
            "revenue": revenue,
            "expenses": expenses,
            "profit": profit,
            "status": (
                "healthy"
                if profit > 0
                else "risk"
            ),
        }
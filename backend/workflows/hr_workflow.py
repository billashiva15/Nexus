from typing import Dict


class HRWorkflow:
    """
    HR workflow automation.
    """

    def employee_attrition_risk(
        self,
        attendance_score: float,
        performance_score: float,
    ) -> Dict:
        average = (
            attendance_score + performance_score
        ) / 2

        if average < 40:
            risk = "high"
        elif average < 70:
            risk = "medium"
        else:
            risk = "low"

        return {
            "attendance_score": attendance_score,
            "performance_score": performance_score,
            "attrition_risk": risk,
        }

    def training_recommendation(
        self,
        department: str,
    ) -> Dict:
        recommendations = {
            "sales": "Advanced CRM and sales communication training.",
            "inventory": "Warehouse automation and logistics training.",
            "finance": "Financial risk analysis training.",
            "support": "Customer communication and escalation handling.",
        }

        return {
            "department": department,
            "recommended_training": recommendations.get(
                department.lower(),
                "General productivity training.",
            ),
        }
from typing import Dict


class SupportTicketWorkflow:
    """
    Customer support workflow automation.
    """

    def classify_ticket(
        self,
        issue: str,
    ) -> Dict:
        issue_lower = issue.lower()

        if "refund" in issue_lower:
            priority = "high"

        elif "delivery" in issue_lower:
            priority = "medium"

        else:
            priority = "low"

        return {
            "issue": issue,
            "priority": priority,
            "department": "customer_support",
        }

    def generate_response(
        self,
        issue_type: str,
    ) -> Dict:
        responses = {
            "refund": "Your refund request has been forwarded to finance team.",
            "delivery": "Our logistics team is checking your shipment status.",
            "payment": "Payment issue has been escalated for review.",
        }

        return {
            "issue_type": issue_type,
            "response": responses.get(
                issue_type.lower(),
                "Support team is reviewing your request.",
            ),
        }
from typing import Any, Dict

from backend.guardrails.finance_data_filter import FinanceDataFilter
from backend.guardrails.moderation import ModerationService
from backend.guardrails.output_sanitizer import OutputSanitizer
from backend.guardrails.pii_detector import PIIDetector
from backend.guardrails.prompt_injection_filter import PromptInjectionFilter
from backend.guardrails.role_based_access import RoleBasedAccess


class PolicyEngine:
    """
    Central guardrail engine for Nexus AI.
    """

    def __init__(self):
        self.pii_detector = PIIDetector()
        self.finance_filter = FinanceDataFilter()
        self.role_access = RoleBasedAccess()
        self.prompt_filter = PromptInjectionFilter()
        self.output_sanitizer = OutputSanitizer()
        self.moderation = ModerationService()

    def validate_user_input(
        self,
        message: str,
    ) -> Dict[str, Any]:
        moderation_result = self.moderation.check(message)

        if not moderation_result["allowed"]:
            return {
                "allowed": False,
                "reason": moderation_result["message"],
            }

        injection_result = self.prompt_filter.detect(message)

        if injection_result["is_injection"]:
            return {
                "allowed": False,
                "reason": self.prompt_filter.blocked_message(),
            }

        return {
            "allowed": True,
            "reason": "Input allowed",
        }

    def validate_permission(
        self,
        user_role: str,
        permission: str,
    ) -> Dict[str, Any]:
        allowed = self.role_access.has_permission(
            user_role=user_role,
            permission=permission,
        )

        return {
            "allowed": allowed,
            "user_role": user_role,
            "permission": permission,
            "reason": "Permission granted" if allowed else "Permission denied",
        }

    def sanitize_output(
        self,
        response: str,
    ) -> str:
        response = self.output_sanitizer.enforce_business_tone(response)
        response = self.output_sanitizer.sanitize(response)
        return response

    def filter_finance_response(
        self,
        data: Dict[str, Any],
        user_role: str,
    ) -> Dict[str, Any]:
        return self.finance_filter.filter_finance_data(
            data=data,
            user_role=user_role,
        )

    def workflow_requires_approval(
        self,
        risk_level: str,
        action_type: str,
    ) -> bool:
        high_risk_actions = {
            "send_email",
            "change_price",
            "refund_payment",
            "delete_data",
            "restock_inventory",
            "launch_campaign",
        }

        if risk_level.lower() in {"high", "critical"}:
            return True

        if action_type in high_risk_actions:
            return True

        return False
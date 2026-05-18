from typing import Any, Dict


class FinanceDataFilter:
    """
    Controls exposure of sensitive finance data based on user role.
    """

    ALLOWED_FINANCE_ROLES = {
        "CEO",
        "Finance Manager",
        "Admin",
    }

    SENSITIVE_KEYS = {
        "payment_value",
        "profit_margin",
        "bank_account",
        "card_number",
        "cash_flow",
        "transaction_id",
    }

    def can_access_finance(self, user_role: str) -> bool:
        return user_role in self.ALLOWED_FINANCE_ROLES

    def filter_finance_data(
        self,
        data: Dict[str, Any],
        user_role: str,
    ) -> Dict[str, Any]:
        if self.can_access_finance(user_role):
            return data

        filtered_data = {}

        for key, value in data.items():
            if key in self.SENSITIVE_KEYS:
                filtered_data[key] = "[RESTRICTED]"
            else:
                filtered_data[key] = value

        return filtered_data
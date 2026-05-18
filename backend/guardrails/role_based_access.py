from typing import Dict, List


class RoleBasedAccess:
    """
    Simple role-based access control for hackathon prototype.
    """

    ROLE_PERMISSIONS: Dict[str, List[str]] = {
        "CEO": [
            "dashboard:all",
            "agent:all",
            "workflow:approve",
            "finance:read",
            "customer:read",
        ],
        "Sales Manager": [
            "dashboard:sales",
            "agent:sales",
            "customer:read",
            "workflow:request",
        ],
        "Inventory Manager": [
            "dashboard:inventory",
            "agent:inventory",
            "workflow:request",
        ],
        "Finance Manager": [
            "dashboard:finance",
            "agent:finance",
            "finance:read",
            "workflow:approve",
        ],
        "HR Manager": [
            "dashboard:hr",
            "agent:hr",
            "workflow:request",
        ],
        "Support Agent": [
            "dashboard:support",
            "agent:support",
            "customer:limited_read",
            "workflow:request",
        ],
        "Customer": [
            "chat:support",
        ],
    }

    def has_permission(
        self,
        user_role: str,
        permission: str,
    ) -> bool:
        permissions = self.ROLE_PERMISSIONS.get(user_role, [])

        if "agent:all" in permissions and permission.startswith("agent:"):
            return True

        if "dashboard:all" in permissions and permission.startswith("dashboard:"):
            return True

        return permission in permissions
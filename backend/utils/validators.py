from backend.utils.constants import AGENT_NAMES, RISK_LEVELS, USER_ROLES


def validate_role(role: str) -> bool:
    return role in USER_ROLES


def validate_agent_name(agent_name: str) -> bool:
    return agent_name in AGENT_NAMES


def validate_risk_level(risk_level: str) -> bool:
    return risk_level in RISK_LEVELS


def validate_non_empty(value: str) -> bool:
    return bool(value and value.strip())
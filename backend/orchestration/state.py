from typing import TypedDict, List, Dict, Any


class AgentState(TypedDict, total=False):
    user_query: str
    user_role: str

    selected_agent: str

    context: Dict[str, Any]

    workflow_required: bool
    approval_required: bool

    workflow_response: Dict[str, Any]

    retrieved_documents: List[Dict[str, Any]]

    agent_response: str

    execution_status: str

    audit_logs: List[Dict[str, Any]]
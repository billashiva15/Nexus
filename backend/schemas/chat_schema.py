from typing import Any, Dict
from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    user_role: str = "CEO"
    session_id: str = "default-session"


class ChatResponse(BaseModel):
    status: str
    intent: str
    response: str
    metadata: Dict[str, Any] = {}
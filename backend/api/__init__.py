from backend.api.agent_routes import router as agent_router
from backend.api.analytics_routes import router as analytics_router
from backend.api.approval_routes import router as approval_router
from backend.api.auth_routes import router as auth_router
from backend.api.chat_routes import router as chat_router
from backend.api.dashboard_routes import router as dashboard_router
from backend.api.rag_routes import router as rag_router
from backend.api.workflow_routes import router as workflow_router

__all__ = [
    "agent_router",
    "analytics_router",
    "approval_router",
    "auth_router",
    "chat_router",
    "dashboard_router",
    "rag_router",
    "workflow_router",
]
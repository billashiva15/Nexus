from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.database import Base, engine

from backend.api.chat_routes import router as chat_router
from backend.api.analytics_routes import router as analytics_router
from backend.api.workflow_routes import router as workflow_router
from backend.api.dashboard_routes import router as dashboard_router
from backend.api.agent_routes import router as agent_router
from backend.api.approval_routes import router as approval_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Nexus AI ERP CRM",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(analytics_router)
app.include_router(workflow_router)
app.include_router(dashboard_router)
app.include_router(agent_router)
app.include_router(approval_router)


@app.get("/")
def root():
    return {
        "app": "Nexus AI ERP CRM",
        "status": "running",
        "version": "1.0.0",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
    }
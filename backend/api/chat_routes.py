from fastapi import APIRouter
from pydantic import BaseModel

from backend.chat.chatbot_service import ChatbotService

router = APIRouter(
    prefix="/chat",
    tags=["AI Chatbot"],
)

chatbot_service = ChatbotService()


class ChatRequest(BaseModel):
    message: str
    user_role: str = "CEO"
    session_id: str = "default-session"


@router.post("/")
def chat(request: ChatRequest):
    return chatbot_service.chat(
        message=request.message,
        user_role=request.user_role,
        session_id=request.session_id,
    )


@router.get("/suggestions")
def suggested_questions():
    return {
        "suggestions": [
            "Give me today's business summary",
            "Which products are performing best?",
            "Do we have inventory shortage risk?",
            "Predict next month revenue",
            "Create festival campaign workflow",
        ]
    }
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/auth", tags=["Authentication"])


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/login")
def login(request: LoginRequest):
    demo_users = {
        "ceo@nexus.com": "CEO",
        "sales@nexus.com": "Sales Manager",
        "inventory@nexus.com": "Inventory Manager",
        "finance@nexus.com": "Finance Manager",
        "hr@nexus.com": "HR Manager",
        "support@nexus.com": "Support Agent",
    }

    role = demo_users.get(request.email.lower())

    if not role:
        return {
            "status": "error",
            "message": "Invalid demo user.",
        }

    return {
        "status": "success",
        "message": "Login successful.",
        "user": {
            "email": request.email,
            "role": role,
        },
        "access_token": "demo-token-for-hackathon",
        "token_type": "bearer",
    }


@router.get("/demo-users")
def demo_users():
    return {
        "users": [
            {"email": "ceo@nexus.com", "role": "CEO"},
            {"email": "sales@nexus.com", "role": "Sales Manager"},
            {"email": "inventory@nexus.com", "role": "Inventory Manager"},
            {"email": "finance@nexus.com", "role": "Finance Manager"},
            {"email": "hr@nexus.com", "role": "HR Manager"},
            {"email": "support@nexus.com", "role": "Support Agent"},
        ]
    }
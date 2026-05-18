from datetime import datetime
from uuid import uuid4


def generate_id(prefix: str = "nexus") -> str:
    return f"{prefix}_{uuid4().hex[:12]}"


def utc_now() -> str:
    return datetime.utcnow().isoformat()


def safe_get(data: dict, key: str, default=None):
    return data.get(key, default) if isinstance(data, dict) else default


def normalize_text(text: str) -> str:
    return " ".join(text.strip().split()).lower()


def success_response(message: str, data=None) -> dict:
    return {
        "status": "success",
        "message": message,
        "data": data,
        "timestamp": utc_now(),
    }


def error_response(message: str, data=None) -> dict:
    return {
        "status": "error",
        "message": message,
        "data": data,
        "timestamp": utc_now(),
    }
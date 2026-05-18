import hashlib
import secrets


def generate_token(length: int = 32) -> str:
    return secrets.token_urlsafe(length)


def hash_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def mask_value(value: str, visible_chars: int = 4) -> str:
    if not value:
        return ""

    if len(value) <= visible_chars:
        return "*" * len(value)

    return value[:visible_chars] + "*" * (len(value) - visible_chars)


def is_demo_token_valid(token: str) -> bool:
    return token == "demo-token-for-hackathon"
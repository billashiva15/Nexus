from backend.llm.groq_client import GroqLLMClient


class QwenClient:
    """
    Qwen model wrapper.

    For hackathon prototype, this can use Groq model routing
    by setting GROQ_MODEL in .env.
    """

    def __init__(self):
        self.client = GroqLLMClient()

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        return self.client.generate(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.25,
        )
from groq import Groq

from backend.config import get_settings


class GroqLLMClient:

    def __init__(self):

        settings = get_settings()

        self.api_key = settings.groq_api_key

        self.client = Groq(
            api_key=self.api_key
        )

        self.model = "qwen/qwen3-32b"

    def generate(self, prompt: str):

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            temperature=0.3,
            max_tokens=1024,
        )

        return response.choices[0].message.content
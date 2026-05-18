from backend.llm.groq_client import GroqLLMClient
from backend.llm.llama_client import LlamaClient
from backend.llm.qwen_client import QwenClient


class ModelRouter:
    """
    Routes tasks to suitable model clients.
    """

    def __init__(self):
        self.groq = GroqLLMClient()
        self.llama = LlamaClient()
        self.qwen = QwenClient()

    def select_model(
        self,
        task_type: str,
    ):
        task = task_type.lower()

        if task in ["reasoning", "workflow", "finance", "strategy"]:
            return self.qwen

        if task in ["chat", "support", "summary", "sales"]:
            return self.llama

        return self.groq

    def generate(
        self,
        task_type: str,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        model = self.select_model(task_type)

        return model.generate(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
        )
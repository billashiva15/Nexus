from backend.llm.model_router import ModelRouter
from backend.llm.prompt_templates import PromptTemplates


class ResponseGenerator:
    """
    Generates grounded RAG responses.
    """

    def __init__(self):
        self.router = ModelRouter()

    def generate(
        self,
        query: str,
        retrieved_documents: list,
    ):
        context = "\n\n".join(
            [
                doc["payload"]["text"]
                for doc in retrieved_documents
            ]
        )

        system_prompt = PromptTemplates.SYSTEM_PROMPT

        user_prompt = f"""
Use the provided business knowledge context to answer the question.

Context:
{context}

Question:
{query}
"""

        response = self.router.generate(
            task_type="chat",
            system_prompt=system_prompt,
            user_prompt=user_prompt,
        )

        return response
from pathlib import Path


class PromptManager:
    """
    Loads system prompts.
    """

    def __init__(self):
        self.prompt_path = Path(
            "backend/prompts/system_prompt.txt"
        )

    def get_system_prompt(self) -> str:
        if not self.prompt_path.exists():
            return (
                "You are Nexus AI, an ERP and CRM business assistant."
            )

        return self.prompt_path.read_text(
            encoding="utf-8"
        )
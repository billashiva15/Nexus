from typing import Dict, List


class ContextBuilder:
    """
    Builds context prompt for the LLM.
    """

    def build_context(
        self,
        user_role: str,
        user_message: str,
        memory_context: List[dict] | None = None,
    ) -> str:
        memory_text = ""

        if memory_context:
            memory_lines = []

            for item in memory_context[-5:]:
                memory_lines.append(
                    f"{item['role']}: {item['message']}"
                )

            memory_text = "\n".join(memory_lines)

        context = f"""
User Role:
{user_role}

Conversation Memory:
{memory_text}

Business Context:
- ERP sales data
- CRM customer data
- Inventory records
- Finance analytics
- Workflow approvals
- Support policies
- Festival planning
- Market intelligence

User Question:
{user_message}
"""

        return context.strip()
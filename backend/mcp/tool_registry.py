from typing import Any, Callable, Dict


class ToolRegistry:
    """
    Registry for MCP-style tools used by agents and chatbot.
    """

    def __init__(self):
        self.tools: Dict[str, Callable[..., Any]] = {}

    def register_tool(
        self,
        name: str,
        function: Callable[..., Any],
    ) -> None:
        self.tools[name] = function

    def list_tools(self) -> list[str]:
        return list(self.tools.keys())

    def has_tool(self, name: str) -> bool:
        return name in self.tools

    def call_tool(
        self,
        name: str,
        **kwargs,
    ) -> Any:
        if name not in self.tools:
            return {
                "status": "error",
                "message": f"Tool '{name}' not registered.",
                "available_tools": self.list_tools(),
            }

        try:
            result = self.tools[name](**kwargs)
            return {
                "status": "success",
                "tool": name,
                "result": result,
            }

        except Exception as error:
            return {
                "status": "error",
                "tool": name,
                "message": str(error),
            }
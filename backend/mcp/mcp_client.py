from typing import Any, Dict

from backend.mcp.tool_registry import ToolRegistry


class MCPClient:
    """
    Client interface used by agents to call MCP tools.
    """

    def __init__(
        self,
        registry: ToolRegistry,
    ):
        self.registry = registry

    def call(
        self,
        tool_name: str,
        arguments: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        arguments = arguments or {}

        return self.registry.call_tool(
            name=tool_name,
            **arguments,
        )

    def available_tools(self) -> list[str]:
        return self.registry.list_tools()
from backend.mcp.mcp_server import MCPServer


class MCPToolNode:
    """
    Executes MCP tools inside orchestration flow.
    """

    def __init__(self):
        self.server = MCPServer()

    def execute(
        self,
        tool_name: str,
        arguments: dict | None = None,
    ):
        return self.server.call_tool(
            tool_name=tool_name,
            arguments=arguments or {},
        )
from backend.mcp.tool_registry import ToolRegistry

from backend.mcp.postgres_tool import PostgresTool
from backend.mcp.qdrant_tool import QdrantTool
from backend.mcp.redis_memory_tool import RedisMemoryTool
from backend.mcp.web_search_tool import WebSearchTool
from backend.mcp.workflow_tool import WorkflowTool
from backend.mcp.approval_tool import ApprovalTool
from backend.mcp.audit_log_tool import AuditLogTool
from backend.mcp.email_tool import EmailTool
from backend.mcp.calendar_tool import CalendarTool


class MCPServer:
    """
    Local MCP-style server for Nexus tools.
    """

    def __init__(self):
        self.registry = ToolRegistry()
        self._register_default_tools()

    def _register_default_tools(self) -> None:
        postgres = PostgresTool()
        qdrant = QdrantTool()
        redis_memory = RedisMemoryTool()
        web_search = WebSearchTool()
        workflow = WorkflowTool()
        approval = ApprovalTool()
        audit_log = AuditLogTool()
        email = EmailTool()
        calendar = CalendarTool()

        self.registry.register_tool("postgres_query", postgres.query)
        self.registry.register_tool("postgres_table_preview", postgres.preview_table)

        self.registry.register_tool("qdrant_search", qdrant.search)
        self.registry.register_tool("qdrant_upsert", qdrant.upsert)

        self.registry.register_tool("redis_save_memory", redis_memory.save_memory)
        self.registry.register_tool("redis_get_memory", redis_memory.get_memory)

        self.registry.register_tool("web_search", web_search.search)

        self.registry.register_tool("workflow_create", workflow.create_workflow)
        self.registry.register_tool("workflow_execute", workflow.execute_workflow)

        self.registry.register_tool("approval_create", approval.create_approval)
        self.registry.register_tool("approval_decide", approval.decide_approval)

        self.registry.register_tool("audit_log", audit_log.log_event)
        self.registry.register_tool("audit_list", audit_log.list_logs)

        self.registry.register_tool("email_send", email.send_email)
        self.registry.register_tool("calendar_create_event", calendar.create_event)

    def list_tools(self):
        return self.registry.list_tools()

    def call_tool(
        self,
        tool_name: str,
        arguments: dict | None = None,
    ):
        arguments = arguments or {}
        return self.registry.call_tool(tool_name, **arguments)
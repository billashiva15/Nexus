from backend.orchestration.router import AgentRouter
from backend.orchestration.workflow_router import WorkflowRouter
from backend.orchestration.nodes import AgentNodes
from backend.orchestration.approval_node import ApprovalNode
from backend.orchestration.human_review_node import HumanReviewNode
from backend.orchestration.mcp_tool_node import MCPToolNode


class ExecutionEngine:
    """
    Main orchestration engine.
    """

    def __init__(self):
        self.router = AgentRouter()
        self.workflow_router = WorkflowRouter()

        self.agent_nodes = AgentNodes()

        self.approval_node = ApprovalNode()
        self.human_review = HumanReviewNode()

        self.mcp_tool = MCPToolNode()

    def run(
        self,
        query: str,
        user_role: str = "CEO",
    ):
        selected_agent = self.router.route(query)

        workflow_required = self.workflow_router.requires_workflow(
            query
        )

        approval_required = self.workflow_router.requires_approval(
            query
        )

        agent_result = self.agent_nodes.execute_agent(
            agent_name=selected_agent,
            query=query,
            context={
                "user_role": user_role,
            },
        )

        approval = None
        review = None

        if workflow_required:
            approval = self.approval_node.create_approval(
                title=query,
                requested_by=user_role,
                risk_level=agent_result.get(
                    "risk_level",
                    "medium",
                ),
            )

            review = self.human_review.review(
                approval_required=approval_required,
                risk_level=agent_result.get(
                    "risk_level",
                    "medium",
                ),
            )

        return {
            "selected_agent": selected_agent,
            "workflow_required": workflow_required,
            "approval_required": approval_required,
            "agent_result": agent_result,
            "approval": approval,
            "review": review,
        }
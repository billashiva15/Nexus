from langgraph.graph import StateGraph, END

from backend.orchestration.state import AgentState
from backend.orchestration.execution_engine import ExecutionEngine


class GraphBuilder:
    """
    Builds LangGraph orchestration workflow.
    """

    def __init__(self):
        self.engine = ExecutionEngine()

    def build(self):
        workflow = StateGraph(AgentState)

        workflow.add_node(
            "execute_query",
            self.execute_query,
        )

        workflow.set_entry_point("execute_query")

        workflow.add_edge(
            "execute_query",
            END,
        )

        return workflow.compile()

    def execute_query(
        self,
        state: AgentState,
    ):
        result = self.engine.run(
            query=state["user_query"],
            user_role=state.get(
                "user_role",
                "CEO",
            ),
        )

        state["selected_agent"] = result["selected_agent"]

        state["workflow_required"] = result["workflow_required"]

        state["approval_required"] = result["approval_required"]

        state["workflow_response"] = result

        state["agent_response"] = str(
            result["agent_result"]
        )

        state["execution_status"] = "completed"

        return state
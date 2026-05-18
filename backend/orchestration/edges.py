class GraphEdges:
    """
    Defines graph transitions.
    """

    def next_step(
        self,
        workflow_required: bool,
        approval_required: bool,
    ) -> str:
        if workflow_required and approval_required:
            return "approval_node"

        if workflow_required:
            return "workflow_execution"

        return "final_response"
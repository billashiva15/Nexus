class WorkflowRouter:
    """
    Decides whether workflow automation is needed.
    """

    WORKFLOW_KEYWORDS = [
        "create workflow",
        "send email",
        "approve",
        "execute",
        "automate",
        "restock",
        "launch campaign",
        "refund",
    ]

    def requires_workflow(
        self,
        query: str,
    ) -> bool:
        query = query.lower()

        return any(
            keyword in query
            for keyword in self.WORKFLOW_KEYWORDS
        )

    def requires_approval(
        self,
        query: str,
    ) -> bool:
        risky_terms = [
            "refund",
            "price",
            "payment",
            "finance",
            "restock",
            "campaign",
        ]

        query = query.lower()

        return any(
            term in query
            for term in risky_terms
        )
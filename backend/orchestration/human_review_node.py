class HumanReviewNode:
    """
    Simulates human approval/review process.
    """

    def review(
        self,
        approval_required: bool,
        risk_level: str,
    ):
        if not approval_required:
            return {
                "approved": True,
                "review_required": False,
            }

        if risk_level in ["high", "critical"]:
            return {
                "approved": False,
                "review_required": True,
                "message": "Human approval required.",
            }

        return {
            "approved": True,
            "review_required": False,
        }
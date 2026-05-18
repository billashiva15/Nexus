from datetime import datetime
from typing import Dict


class EmailTool:
    """
    Demo email tool.

    Production options:
    - SMTP
    - SendGrid
    - AWS SES
    - Gmail API
    """

    def send_email(
        self,
        to: str,
        subject: str,
        body: str,
    ) -> Dict:
        return {
            "status": "simulated",
            "message": "Email sending simulated successfully.",
            "to": to,
            "subject": subject,
            "body_preview": body[:120],
            "sent_at": datetime.utcnow().isoformat(),
        }
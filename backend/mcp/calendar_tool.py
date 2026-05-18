from datetime import datetime
from typing import Dict


class CalendarTool:
    """
    Demo calendar tool.

    Production options:
    - Google Calendar API
    - Outlook Calendar API
    """

    def create_event(
        self,
        title: str,
        start_time: str,
        end_time: str,
        description: str | None = None,
    ) -> Dict:
        return {
            "status": "simulated",
            "message": "Calendar event created successfully.",
            "event": {
                "title": title,
                "start_time": start_time,
                "end_time": end_time,
                "description": description,
                "created_at": datetime.utcnow().isoformat(),
            },
        }
from sqlalchemy import Boolean, Column, Integer, String, Text

from backend.database import Base


class Workflow(Base):
    __tablename__ = "workflows"

    id = Column(Integer, primary_key=True, index=True)

    workflow_id = Column(String, unique=True, nullable=False, index=True)

    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)

    department = Column(String, nullable=True)
    requested_by = Column(String, nullable=False)

    risk_level = Column(String, default="medium")

    approval_required = Column(Boolean, default=True)

    status = Column(String, default="pending_approval")

    approval_id = Column(String, nullable=True)

    created_at = Column(String, nullable=True)
    approved_at = Column(String, nullable=True)
    executed_at = Column(String, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "workflow_id": self.workflow_id,
            "title": self.title,
            "description": self.description,
            "department": self.department,
            "requested_by": self.requested_by,
            "risk_level": self.risk_level,
            "approval_required": self.approval_required,
            "status": self.status,
            "approval_id": self.approval_id,
            "created_at": self.created_at,
            "approved_at": self.approved_at,
            "executed_at": self.executed_at,
        }
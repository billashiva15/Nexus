from sqlalchemy import Column, Integer, String, Text

from backend.database import Base


class Approval(Base):
    __tablename__ = "approvals"

    id = Column(Integer, primary_key=True, index=True)

    approval_id = Column(String, unique=True, nullable=False, index=True)

    workflow_id = Column(String, nullable=True, index=True)

    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)

    requested_by = Column(String, nullable=False)
    approval_required_from = Column(String, nullable=False)

    risk_level = Column(String, default="medium")

    status = Column(String, default="pending")

    decision = Column(String, nullable=True)
    approved_by = Column(String, nullable=True)
    comment = Column(Text, nullable=True)

    created_at = Column(String, nullable=True)
    updated_at = Column(String, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "approval_id": self.approval_id,
            "workflow_id": self.workflow_id,
            "title": self.title,
            "description": self.description,
            "requested_by": self.requested_by,
            "approval_required_from": self.approval_required_from,
            "risk_level": self.risk_level,
            "status": self.status,
            "decision": self.decision,
            "approved_by": self.approved_by,
            "comment": self.comment,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
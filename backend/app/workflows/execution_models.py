from sqlalchemy import Column, String, Text, DateTime, ForeignKey, func, text
from sqlalchemy.dialects.postgresql import UUID

from app.database.database import Base


class WorkflowExecution(Base):
    __tablename__ = "workflow_executions"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()")
    )

    workflow_id = Column(
        UUID(as_uuid=True),
        ForeignKey("workflows.id", ondelete="CASCADE"),
        nullable=False
    )

    status = Column(
        String(30),
        nullable=False,
        server_default=text("'pending'")
    )

    started_at = Column(DateTime(timezone=True), nullable=True)

    finished_at = Column(DateTime(timezone=True), nullable=True)

    error_message = Column(Text, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )
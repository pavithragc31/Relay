import uuid

from sqlalchemy import Column, String, Text, DateTime, func, text
from sqlalchemy.dialects.postgresql import UUID

from app.database.database import Base


class Workflow(Base):
    __tablename__ = "workflows"

    # Unique identifier for every workflow
    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()")
    )

    # Workflow information
    name = Column(String(100), nullable=False)

    description = Column(
        Text,
        nullable=False,
        server_default=text("''")
    )

    # Current workflow status
    status = Column(
        String(30),
        nullable=False,
        server_default=text("'created'")
    )

    # Automatically records creation date and time
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )
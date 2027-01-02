from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field, ConfigDict


class WorkflowCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    description: str = Field(default="", max_length=500)


class WorkflowResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str
    status: str
    created_at: datetime
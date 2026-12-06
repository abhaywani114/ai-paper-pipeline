from datetime import datetime
from pydantic import BaseModel, ConfigDict


class JobCreated(BaseModel):
    id: int
    status: str


class JobStatus(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: str
    error_message: str | None = None
    article_id: int | None = None
    created_at: datetime
    completed_at: datetime | None = None

import uuid
from datetime import datetime

from pydantic import AnyHttpUrl, BaseModel, ConfigDict, Field

from app.models.automation import AutomationStatus
from app.schemas.department import DepartmentRead


class AutomationBase(BaseModel):
    name: str = Field(min_length=3, max_length=150)
    description: str | None = Field(default=None, max_length=5000)
    owner: str = Field(min_length=2, max_length=120)
    status: AutomationStatus = AutomationStatus.draft
    technology: str | None = Field(default=None, max_length=80)
    repository_url: AnyHttpUrl | None = None
    configuration: dict = Field(default_factory=dict)


class AutomationCreate(AutomationBase):
    department_id: uuid.UUID


class AutomationUpdate(AutomationBase):
    department_id: uuid.UUID


class AutomationRead(AutomationBase):
    id: uuid.UUID
    department_id: uuid.UUID
    department: DepartmentRead
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

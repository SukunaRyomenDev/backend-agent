import uuid

from pydantic import BaseModel, ConfigDict, Field


class DepartmentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    slug: str = Field(pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$", max_length=80)


class DepartmentRead(DepartmentCreate):
    id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)

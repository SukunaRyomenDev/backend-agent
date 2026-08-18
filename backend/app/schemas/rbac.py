import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ViewBase(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    path: str = Field(pattern=r"^/", max_length=200)
    description: str | None = Field(default=None, max_length=2000)


class ViewCreate(ViewBase):
    pass


class ViewUpdate(ViewBase):
    pass


class ViewRead(ViewBase):
    id: uuid.UUID
    model_config = ConfigDict(from_attributes=True)


class RoleBase(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    description: str | None = Field(default=None, max_length=2000)


class RoleCreate(RoleBase):
    pass


class RoleUpdate(RoleBase):
    pass


class RoleRead(RoleBase):
    id: uuid.UUID
    views: list[ViewRead] = []
    model_config = ConfigDict(from_attributes=True)


class RolePermissionsUpdate(BaseModel):
    view_ids: list[uuid.UUID] = Field(default_factory=list)


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)
    full_name: str = Field(min_length=2, max_length=160)
    is_active: bool = True
    role_id: uuid.UUID


class UserUpdate(BaseModel):
    full_name: str = Field(min_length=2, max_length=160)
    is_active: bool
    role_id: uuid.UUID
    password: str | None = Field(default=None, min_length=12, max_length=128)


class UserRead(BaseModel):
    id: uuid.UUID
    email: EmailStr
    full_name: str
    is_active: bool
    role_id: uuid.UUID
    created_at: datetime
    role: RoleRead
    model_config = ConfigDict(from_attributes=True)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenRead(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ProfileRead(UserRead):
    authorized_views: list[ViewRead] = []

import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.security import create_access_token, decode_access_token
from app.db.session import get_db
from app.schemas.rbac import (
    LoginRequest,
    ProfileRead,
    RoleCreate,
    RolePermissionsUpdate,
    RoleRead,
    RoleUpdate,
    TokenRead,
    UserCreate,
    UserRead,
    UserUpdate,
    ViewCreate,
    ViewRead,
    ViewUpdate,
)
from app.services.rbac import RbacService

router = APIRouter(prefix="/rbac", tags=["RBAC"])
security = HTTPBearer()


def get_service(db: Session = Depends(get_db)) -> RbacService:
    return RbacService(db)


def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
    service: Annotated[RbacService, Depends(get_service)],
):
    user_id = decode_access_token(credentials.credentials)
    try:
        user = service.get_user(uuid.UUID(user_id)) if user_id else None
    except ValueError:
        user = None
    if user is None or not user.is_active:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    return user


@router.post("/auth/login", response_model=TokenRead)
def login(payload: LoginRequest, service: RbacService = Depends(get_service)) -> TokenRead:
    user = service.authenticate(str(payload.email), payload.password)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return TokenRead(access_token=create_access_token(str(user.id)))


@router.get("/auth/me", response_model=ProfileRead)
def get_profile(user=Depends(get_current_user)) -> ProfileRead:
    return ProfileRead.model_validate(user, from_attributes=True).model_copy(
        update={"authorized_views": user.role.views}
    )


@router.get("/roles", response_model=list[RoleRead])
def list_roles(service: RbacService = Depends(get_service)) -> list[RoleRead]:
    return service.list_roles()


@router.post("/roles", response_model=RoleRead, status_code=status.HTTP_201_CREATED)
def create_role(payload: RoleCreate, service: RbacService = Depends(get_service)) -> RoleRead:
    try:
        return service.create_role(payload)
    except IntegrityError as exc:
        service.db.rollback()
        raise HTTPException(status_code=409, detail="Role name already exists") from exc


@router.put("/roles/{role_id}", response_model=RoleRead)
def update_role(role_id: uuid.UUID, payload: RoleUpdate, service: RbacService = Depends(get_service)) -> RoleRead:
    role = service.get_role(role_id)
    if role is None:
        raise HTTPException(status_code=404, detail="Role not found")
    return service.update_role(role, payload)


@router.delete("/roles/{role_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_role(role_id: uuid.UUID, service: RbacService = Depends(get_service)) -> None:
    role = service.get_role(role_id)
    if role is None:
        raise HTTPException(status_code=404, detail="Role not found")
    try:
        service.delete_role(role)
    except IntegrityError as exc:
        service.db.rollback()
        raise HTTPException(status_code=409, detail="Role is assigned to one or more users") from exc


@router.put("/roles/{role_id}/views", response_model=RoleRead)
def set_role_permissions(
    role_id: uuid.UUID, payload: RolePermissionsUpdate, service: RbacService = Depends(get_service)
) -> RoleRead:
    role = service.get_role(role_id)
    if role is None:
        raise HTTPException(status_code=404, detail="Role not found")
    try:
        return service.set_role_permissions(role, payload.view_ids)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get("/views", response_model=list[ViewRead])
def list_views(service: RbacService = Depends(get_service)) -> list[ViewRead]:
    return service.list_views()


@router.post("/views", response_model=ViewRead, status_code=status.HTTP_201_CREATED)
def create_view(payload: ViewCreate, service: RbacService = Depends(get_service)) -> ViewRead:
    try:
        return service.create_view(payload)
    except IntegrityError as exc:
        service.db.rollback()
        raise HTTPException(status_code=409, detail="View name or path already exists") from exc


@router.put("/views/{view_id}", response_model=ViewRead)
def update_view(view_id: uuid.UUID, payload: ViewUpdate, service: RbacService = Depends(get_service)) -> ViewRead:
    view = service.get_view(view_id)
    if view is None:
        raise HTTPException(status_code=404, detail="View not found")
    try:
        return service.update_view(view, payload)
    except IntegrityError as exc:
        service.db.rollback()
        raise HTTPException(status_code=409, detail="View name or path already exists") from exc


@router.delete("/views/{view_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_view(view_id: uuid.UUID, service: RbacService = Depends(get_service)) -> None:
    view = service.get_view(view_id)
    if view is None:
        raise HTTPException(status_code=404, detail="View not found")
    service.delete_view(view)


@router.get("/users", response_model=list[UserRead])
def list_users(service: RbacService = Depends(get_service)) -> list[UserRead]:
    return service.list_users()


@router.get("/users/{user_id}", response_model=UserRead)
def get_user(user_id: uuid.UUID, service: RbacService = Depends(get_service)) -> UserRead:
    user = service.get_user(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.post("/users", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, service: RbacService = Depends(get_service)) -> UserRead:
    try:
        return service.create_user(payload)
    except IntegrityError as exc:
        service.db.rollback()
        raise HTTPException(status_code=422, detail="Email or role is invalid") from exc


@router.put("/users/{user_id}", response_model=UserRead)
def update_user(user_id: uuid.UUID, payload: UserUpdate, service: RbacService = Depends(get_service)) -> UserRead:
    user = service.get_user(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    try:
        return service.update_user(user, payload)
    except IntegrityError as exc:
        service.db.rollback()
        raise HTTPException(status_code=422, detail="Role is invalid") from exc


@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: uuid.UUID, service: RbacService = Depends(get_service)) -> None:
    user = service.get_user(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    service.delete_user(user)

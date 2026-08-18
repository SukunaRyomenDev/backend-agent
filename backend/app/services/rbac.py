import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.core.security import hash_password, verify_password
from app.models.rbac import Role, View
from app.models.user import User
from app.schemas.rbac import RoleCreate, RoleUpdate, UserCreate, UserUpdate, ViewCreate, ViewUpdate


class RbacService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_roles(self) -> list[Role]:
        statement = select(Role).options(selectinload(Role.views)).order_by(Role.name)
        return list(self.db.scalars(statement))

    def get_role(self, role_id: uuid.UUID) -> Role | None:
        return self.db.scalar(select(Role).options(selectinload(Role.views)).where(Role.id == role_id))

    def create_role(self, payload: RoleCreate) -> Role:
        role = Role(**payload.model_dump())
        self.db.add(role)
        self.db.commit()
        return self.get_role(role.id)  # type: ignore[return-value]

    def update_role(self, role: Role, payload: RoleUpdate) -> Role:
        for field, value in payload.model_dump().items():
            setattr(role, field, value)
        self.db.commit()
        return self.get_role(role.id)  # type: ignore[return-value]

    def delete_role(self, role: Role) -> None:
        self.db.delete(role)
        self.db.commit()

    def list_views(self) -> list[View]:
        return list(self.db.scalars(select(View).order_by(View.path)))

    def create_view(self, payload: ViewCreate) -> View:
        view = View(**payload.model_dump())
        self.db.add(view)
        self.db.commit()
        self.db.refresh(view)
        return view

    def get_view(self, view_id: uuid.UUID) -> View | None:
        return self.db.get(View, view_id)

    def update_view(self, view: View, payload: ViewUpdate) -> View:
        for field, value in payload.model_dump().items():
            setattr(view, field, value)
        self.db.commit()
        self.db.refresh(view)
        return view

    def delete_view(self, view: View) -> None:
        self.db.delete(view)
        self.db.commit()

    def set_role_permissions(self, role: Role, view_ids: list[uuid.UUID]) -> Role:
        views = list(self.db.scalars(select(View).where(View.id.in_(view_ids)))) if view_ids else []
        if len(views) != len(set(view_ids)):
            raise ValueError("One or more views do not exist")
        role.views = views
        self.db.commit()
        return self.get_role(role.id)  # type: ignore[return-value]

    def list_users(self) -> list[User]:
        statement = select(User).options(joinedload(User.role).selectinload(Role.views)).order_by(User.full_name)
        return list(self.db.scalars(statement))

    def get_user(self, user_id: uuid.UUID) -> User | None:
        statement = select(User).options(joinedload(User.role).selectinload(Role.views)).where(User.id == user_id)
        return self.db.scalar(statement)

    def get_user_by_email(self, email: str) -> User | None:
        statement = select(User).options(joinedload(User.role).selectinload(Role.views)).where(User.email == email)
        return self.db.scalar(statement)

    def create_user(self, payload: UserCreate) -> User:
        values = payload.model_dump(exclude={"password"})
        user = User(**values, hashed_password=hash_password(payload.password))
        self.db.add(user)
        self.db.commit()
        return self.get_user(user.id)  # type: ignore[return-value]

    def update_user(self, user: User, payload: UserUpdate) -> User:
        values = payload.model_dump(exclude={"password"})
        for field, value in values.items():
            setattr(user, field, value)
        if payload.password:
            user.hashed_password = hash_password(payload.password)
        self.db.commit()
        return self.get_user(user.id)  # type: ignore[return-value]

    def delete_user(self, user: User) -> None:
        self.db.delete(user)
        self.db.commit()

    def authenticate(self, email: str, password: str) -> User | None:
        user = self.get_user_by_email(email)
        if user is None or not user.is_active or not verify_password(password, user.hashed_password):
            return None
        return user

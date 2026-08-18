import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Automation, Department
from app.schemas.automation import AutomationCreate, AutomationUpdate
from app.schemas.department import DepartmentCreate


class AdministrationService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_departments(self) -> list[Department]:
        return list(self.db.scalars(select(Department).order_by(Department.name)))

    def create_department(self, payload: DepartmentCreate) -> Department:
        department = Department(**payload.model_dump())
        self.db.add(department)
        self.db.commit()
        self.db.refresh(department)
        return department

    def list_automations(self, department_id: uuid.UUID | None = None) -> list[Automation]:
        statement = (
            select(Automation)
            .options(selectinload(Automation.department))
            .order_by(Automation.created_at.desc())
        )
        if department_id:
            statement = statement.where(Automation.department_id == department_id)
        return list(self.db.scalars(statement))

    def get_automation(self, automation_id: uuid.UUID) -> Automation | None:
        return self.db.scalar(
            select(Automation)
            .options(selectinload(Automation.department))
            .where(Automation.id == automation_id)
        )

    def create_automation(self, payload: AutomationCreate) -> Automation:
        automation = Automation(**payload.model_dump(mode="json"))
        self.db.add(automation)
        self.db.commit()
        return self.get_automation(automation.id)  # type: ignore[return-value]

    def update_automation(self, automation: Automation, payload: AutomationUpdate) -> Automation:
        for field, value in payload.model_dump(mode="json").items():
            setattr(automation, field, value)
        self.db.commit()
        return self.get_automation(automation.id)  # type: ignore[return-value]

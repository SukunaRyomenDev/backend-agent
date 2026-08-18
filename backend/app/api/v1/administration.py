import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.automation import AutomationCreate, AutomationRead, AutomationUpdate
from app.schemas.department import DepartmentCreate, DepartmentRead
from app.services.administration import AdministrationService

router = APIRouter(prefix="/administration", tags=["Administration"])


def get_service(db: Session = Depends(get_db)) -> AdministrationService:
    return AdministrationService(db)


@router.get("/departments", response_model=list[DepartmentRead])
def list_departments(service: AdministrationService = Depends(get_service)) -> list[DepartmentRead]:
    return service.list_departments()


@router.post("/departments", response_model=DepartmentRead, status_code=status.HTTP_201_CREATED)
def create_department(
    payload: DepartmentCreate, service: AdministrationService = Depends(get_service)
) -> DepartmentRead:
    try:
        return service.create_department(payload)
    except IntegrityError as exc:
        service.db.rollback()
        raise HTTPException(
            status_code=409, detail="A department with that slug already exists"
        ) from exc


@router.get("/automations", response_model=list[AutomationRead])
def list_automations(
    department_id: uuid.UUID | None = None, service: AdministrationService = Depends(get_service)
) -> list[AutomationRead]:
    return service.list_automations(department_id)


@router.get("/automations/{automation_id}", response_model=AutomationRead)
def get_automation(
    automation_id: uuid.UUID, service: AdministrationService = Depends(get_service)
) -> AutomationRead:
    automation = service.get_automation(automation_id)
    if automation is None:
        raise HTTPException(status_code=404, detail="Automation not found")
    return automation


@router.post("/automations", response_model=AutomationRead, status_code=status.HTTP_201_CREATED)
def create_automation(
    payload: AutomationCreate, service: AdministrationService = Depends(get_service)
) -> AutomationRead:
    try:
        return service.create_automation(payload)
    except IntegrityError as exc:
        service.db.rollback()
        raise HTTPException(
            status_code=422, detail="The selected department does not exist"
        ) from exc


@router.put("/automations/{automation_id}", response_model=AutomationRead)
def update_automation(
    automation_id: uuid.UUID,
    payload: AutomationUpdate,
    service: AdministrationService = Depends(get_service),
) -> AutomationRead:
    automation = service.get_automation(automation_id)
    if automation is None:
        raise HTTPException(status_code=404, detail="Automation not found")
    try:
        return service.update_automation(automation, payload)
    except IntegrityError as exc:
        service.db.rollback()
        raise HTTPException(
            status_code=422, detail="The selected department does not exist"
        ) from exc

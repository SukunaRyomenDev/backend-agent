from fastapi import APIRouter

from app.api.v1.administration import router as administration_router
from app.api.v1.rbac import router as rbac_router

api_router = APIRouter()
api_router.include_router(administration_router)
api_router.include_router(rbac_router)

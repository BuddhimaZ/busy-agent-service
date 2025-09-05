from .logging import router as logging_router

from fastapi import APIRouter

router = APIRouter()
router.include_router(logging_router, prefix="/logging", tags=["logging"])

__all__ = ["router"]

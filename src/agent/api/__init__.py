from .dev import router as dev_router

from fastapi import APIRouter

router = APIRouter()
router.include_router(dev_router, prefix="/dev", tags=["dev"])

__all__ = ["router"]

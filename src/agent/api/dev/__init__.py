import os
from fastapi import APIRouter

from .debug import router as debug_router

ENABLE_DEBUG_ENDPOINTS = os.getenv("ENABLE_DEBUG_ENDPOINTS", "false").lower() == "true"

router = APIRouter()

if ENABLE_DEBUG_ENDPOINTS:
    router.include_router(debug_router, prefix="/debug", tags=["debug"])

__all__ = ["router"]

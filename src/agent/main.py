try:
    # We will only use dotenv in development, so it's an optional dependency
    # For production, we expect environment variables to be set in the environment
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    def load_dotenv():
        # Create a no-op load_dotenv function if dotenv is not installed
        # This is just to satisfy the linter; in production, we won't call this function.
        pass
    pass

import os
import logging

from fastapi import FastAPI

from .api import router
from .middleware import TimerMiddleware
from .middleware import LoggingMiddleware

# Load the environment variables
ENABLE_HEALTH_ENDPOINT = os.getenv("ENABLE_HEALTH_ENDPOINT", "false").lower() == "true"
ENABLE_TIMER_MIDDLEWARE = os.getenv("ENABLE_TIMER_MIDDLEWARE", "false").lower() == "true"
ENABLE_LOGGING_MIDDLEWARE = os.getenv("ENABLE_LOGGING_MIDDLEWARE", "false").lower() == "true"
ENABLE_LOGGING_MANAGER = os.getenv("ENABLE_LOGGING_MANAGER", "false").lower() == "true"

logger = logging.getLogger(__name__)

app = FastAPI()

if ENABLE_TIMER_MIDDLEWARE:
    app.add_middleware(TimerMiddleware)
    logger.info("TimerMiddleware enabled")

if ENABLE_LOGGING_MIDDLEWARE:
    app.add_middleware(LoggingMiddleware)
    logger.info("LoggingMiddleware enabled")

if ENABLE_HEALTH_ENDPOINT:
    @app.get("/health", tags=["health"])
    async def health_check():
        return {"status": "ok"}
    logger.info("Health endpoint enabled")

app.include_router(router, prefix="/api")

if ENABLE_LOGGING_MANAGER:
    from fastapi import Request
    from fastapi.responses import HTMLResponse
    from fastapi.staticfiles import StaticFiles
    from fastapi.templating import Jinja2Templates

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    TEMPLATES_DIR = os.path.join(BASE_DIR, "html", "templates")
    STATIC_DIR = os.path.join(BASE_DIR, "html", "static")

    templates = Jinja2Templates(directory=TEMPLATES_DIR)
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    @app.get("/dev/debug/manager", response_class=HTMLResponse)
    async def debug_ui(request: Request):
        return templates.TemplateResponse("debug.html", {"request": request})


__all__ = ["app"]

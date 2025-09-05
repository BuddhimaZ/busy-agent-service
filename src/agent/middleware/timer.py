import time

from fastapi import Request
from fastapi import Response

from starlette.middleware.base import BaseHTTPMiddleware

from starlette.types import ASGIApp


class TimerMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):
        start_time = time.perf_counter()

        response: Response = await call_next(request)

        process_time = time.perf_counter() - start_time
        response.headers["X-Process-Time"] = f"{process_time:.4f}s"

        return response

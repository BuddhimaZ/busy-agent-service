import json
import logging
import uuid

from typing import Callable

from fastapi import Request
from fastapi import Response

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        # Generate unique request ID
        request_id = str(uuid.uuid4())

        # --- Capture Request ---
        body_bytes = await request.body()
        try:
            body_str = body_bytes.decode("utf-8")
            request_content = json.loads(body_str)
        except (UnicodeDecodeError, json.JSONDecodeError, TypeError) as e:
            request_content = body_bytes.decode("utf-8", errors="ignore")

        logger.info(
            f"{request_id} REQUEST: "
            f"method={request.method} "
            f"path={request.url.path} "
            f"headers={dict(request.headers)} "
            f"body={request_content}"
        )

        # Recreate the request so downstream handlers can still read it
        async def receive():
            return {"type": "http.request", "body": body_bytes}

        request = Request(request.scope, receive)

        # --- Capture Response ---
        response = await call_next(request)

        resp_body = b""
        async for chunk in response.body_iterator:
            resp_body += chunk

        # Rebuild response (body_iterator can only be read once)
        new_response = Response(
            content=resp_body,
            status_code=response.status_code,
            headers=dict(response.headers),
            media_type=response.media_type,
        )

        # Add request ID header for traceability
        new_response.headers["X-Request-ID"] = request_id

        try:
            resp_text = resp_body.decode("utf-8")
        except UnicodeDecodeError as e:
            resp_text = str(resp_body)

        logger.info(
            f"{request_id} RESPONSE: "
            f"status_code={response.status_code} "
            f"headers={dict(response.headers)} "
            f"body={resp_text}"
        )

        return new_response

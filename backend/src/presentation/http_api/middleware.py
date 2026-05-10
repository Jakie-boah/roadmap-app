from dataclasses import asdict

import structlog
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

from src.domain.errors import ValidationError


class ErrorHandlerMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):
        dishka_container = request.state.dishka_container

        logger = await dishka_container.get(structlog.BoundLogger)

        try:
            return await call_next(request)

        except ValidationError as e:
            logger.error(e)
            return JSONResponse(asdict(e), status_code=400)

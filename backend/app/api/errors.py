from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.exceptions import (
    AssetError,
    AvatarFlowError,
    ConfigurationError,
    JobError,
    ModelError,
    PipelineError,
    ProviderError,
    ValidationError,
)

_EXCEPTION_STATUS_MAP: list[tuple[type[AvatarFlowError], int]] = [
    (ValidationError, 400),
    (JobError, 404),
    (ProviderError, 502),
    (ConfigurationError, 500),
    (PipelineError, 500),
    (AssetError, 500),
    (ModelError, 500),
]


def _get_status_code(exc: AvatarFlowError) -> int:
    for exc_type, status in _EXCEPTION_STATUS_MAP:
        if isinstance(exc, exc_type):
            return status
    return 500


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AvatarFlowError)
    async def avatarflow_error_handler(_request: Request, exc: AvatarFlowError):
        status_code = _get_status_code(exc)
        return JSONResponse(
            status_code=status_code,
            content={
                "error": type(exc).__name__,
                "message": str(exc),
                "type": "avatarflow_error",
            },
        )

    @app.exception_handler(ValidationError)
    async def validation_error_handler(_request: Request, exc: ValidationError):
        return JSONResponse(
            status_code=400,
            content={
                "error": "ValidationError",
                "message": str(exc),
                "type": "avatarflow_error",
            },
        )

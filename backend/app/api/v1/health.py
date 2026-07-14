from datetime import UTC, datetime

from fastapi import APIRouter, Request

from app import __version__
from app.config.settings import get_settings
from app.schemas.health import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
async def health_check(request: Request) -> HealthResponse:
    settings = get_settings()
    now = datetime.now(tz=UTC)
    start_time = getattr(request.app.state, "start_time", now)
    uptime = (now - start_time).total_seconds()

    return HealthResponse(
        status="ok",
        version=__version__,
        uptime_seconds=uptime,
        environment=settings.app_env,
        timestamp=now,
    )

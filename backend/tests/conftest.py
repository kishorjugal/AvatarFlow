from collections.abc import AsyncIterator

import pytest
from app.config.settings import Settings, get_settings
from app.main import create_app
from asgi_lifespan import LifespanManager
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient


@pytest.fixture(autouse=True)
def _reset_settings_cache():
    get_settings.cache_clear()
    yield


@pytest.fixture
def test_settings() -> Settings:
    return get_settings()


@pytest.fixture
def app() -> FastAPI:
    return create_app()


@pytest.fixture
async def client(app: FastAPI) -> AsyncIterator[AsyncClient]:
    transport = ASGITransport(app=app)
    async with (
        LifespanManager(app) as _,
        AsyncClient(transport=transport, base_url="http://test") as ac,
    ):
        yield ac

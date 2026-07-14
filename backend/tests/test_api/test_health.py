import os

import pytest


@pytest.fixture(autouse=True)
def _test_env():
    env_vars = {
        "APP_ENV": "testing",
        "DEBUG": "false",
        "LOG_LEVEL": "WARNING",
        "SECRET_KEY": "test-secret-key",
        "RATE_LIMIT_ENABLED": "false",
    }
    for key, value in env_vars.items():
        os.environ[key] = value
    yield
    for key in env_vars:
        os.environ.pop(key, None)


class TestHealthEndpoint:
    async def test_health_returns_200(self, client):
        response = await client.get("/api/v1/health")
        assert response.status_code == 200

    async def test_health_returns_ok_status(self, client):
        response = await client.get("/api/v1/health")
        data = response.json()
        assert data["status"] == "ok"

    async def test_health_returns_version(self, client):
        response = await client.get("/api/v1/health")
        data = response.json()
        assert isinstance(data["version"], str)
        assert len(data["version"]) > 0

    async def test_health_returns_environment(self, client):
        response = await client.get("/api/v1/health")
        data = response.json()
        assert data["environment"] == "testing"

    async def test_health_returns_uptime(self, client):
        response = await client.get("/api/v1/health")
        data = response.json()
        assert isinstance(data["uptime_seconds"], float)
        assert data["uptime_seconds"] >= 0

    async def test_health_returns_timestamp(self, client):
        response = await client.get("/api/v1/health")
        data = response.json()
        assert "timestamp" in data

    async def test_health_response_shape(self, client):
        response = await client.get("/api/v1/health")
        data = response.json()
        assert set(data.keys()) == {
            "status",
            "version",
            "uptime_seconds",
            "environment",
            "timestamp",
        }

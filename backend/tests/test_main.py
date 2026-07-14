from app import __version__
from fastapi import FastAPI


def _collect_paths(app: FastAPI) -> set[str]:
    paths: set[str] = set()
    for route in app.routes:
        if hasattr(route, "path"):
            paths.add(route.path)
        elif hasattr(route, "include_context"):
            prefix = route.include_context.prefix
            original = getattr(route, "original_router", None)
            if original and hasattr(original, "routes"):
                for r in original.routes:
                    if hasattr(r, "path"):
                        paths.add(f"{prefix}{r.path}")
    return paths


class TestCreateApp:
    def test_create_app_returns_fastapi_instance(self, app):
        assert isinstance(app, FastAPI)

    def test_app_title(self, app):
        assert app.title == "AvatarFlow"

    def test_app_version(self, app):
        assert app.version == __version__

    def test_app_has_cors_middleware(self, app):
        middleware = [m for m in app.user_middleware]
        names = [m.cls.__name__ for m in middleware]
        assert "CORSMiddleware" in names

    def test_app_includes_health_route(self, app):
        paths = _collect_paths(app)
        assert "/api/v1/health" in paths

    def test_docs_enabled_in_non_production(self):
        from app.config.settings import get_settings

        get_settings.cache_clear()
        import os

        os.environ["APP_ENV"] = "development"
        get_settings.cache_clear()

        from app.main import create_app

        test_app = create_app()
        assert test_app.docs_url is not None

        get_settings.cache_clear()
        os.environ.pop("APP_ENV", None)

    def test_docs_disabled_in_production(self):
        from app.config.settings import get_settings

        get_settings.cache_clear()
        import os

        os.environ["APP_ENV"] = "production"
        get_settings.cache_clear()

        from app.main import create_app

        test_app = create_app()
        assert test_app.docs_url is None
        assert test_app.redoc_url is None

        get_settings.cache_clear()
        os.environ.pop("APP_ENV", None)

import os

from app.config.settings import Settings, get_settings


class TestSettingsDefaults:
    def test_default_app_name(self):
        settings = Settings()
        assert settings.app_name == "AvatarFlow"

    def test_default_env_is_development(self):
        os.environ.pop("APP_ENV", None)
        settings = Settings()
        assert settings.app_env == "development"

    def test_default_port(self):
        settings = Settings()
        assert settings.port == 8000


class TestSettingsEnvOverrides:
    def test_app_env_from_env_var(self):
        settings = Settings(app_env="production")
        assert settings.app_env == "production"
        assert settings.is_production is True

    def test_debug_from_env_var(self):
        settings = Settings(debug=False)
        assert settings.debug is False

    def test_log_level_from_env_var(self):
        settings = Settings(log_level="DEBUG")
        assert settings.log_level == "DEBUG"


class TestSettingsProperties:
    def test_is_development_true(self):
        settings = Settings(app_env="development")
        assert settings.is_development is True
        assert settings.is_production is False
        assert settings.is_testing is False

    def test_is_production_true(self):
        settings = Settings(app_env="production")
        assert settings.is_production is True
        assert settings.is_development is False

    def test_is_testing_true(self):
        settings = Settings(app_env="testing")
        assert settings.is_testing is True

    def test_is_offline_true(self):
        settings = Settings(app_env="offline")
        assert settings.is_offline is True


class TestGetSettings:
    def test_get_settings_returns_settings_instance(self):
        settings = get_settings()
        assert isinstance(settings, Settings)

    def test_get_settings_is_cached(self):
        s1 = get_settings()
        s2 = get_settings()
        assert s1 is s2

    def test_get_settings_cache_can_be_cleared(self):
        s1 = get_settings()
        get_settings.cache_clear()
        s2 = get_settings()
        assert s1 is not s2


class TestSettingsFromEnvironment:
    def test_custom_port_from_environ(self):
        os.environ["PORT"] = "9000"
        try:
            get_settings.cache_clear()
            settings = get_settings()
            assert settings.port == 9000
        finally:
            del os.environ["PORT"]
            get_settings.cache_clear()

    def test_custom_host_from_environ(self):
        os.environ["HOST"] = "127.0.0.1"
        try:
            get_settings.cache_clear()
            settings = get_settings()
            assert settings.host == "127.0.0.1"
        finally:
            del os.environ["HOST"]
            get_settings.cache_clear()

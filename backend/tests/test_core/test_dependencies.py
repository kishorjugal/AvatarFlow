from app.config.settings import Settings
from app.core.dependencies import ApplicationContainer, create_container


class TestApplicationContainer:
    def test_container_creates_config_singleton(self):
        container = ApplicationContainer()
        config = container.config()
        assert isinstance(config, Settings)
        assert config.app_name == "AvatarFlow"

    def test_config_is_singleton(self):
        container = ApplicationContainer()
        c1 = container.config()
        c2 = container.config()
        assert c1 is c2


class TestCreateContainer:
    def test_create_container_resolves_config(self):
        container = create_container()
        assert hasattr(container, "config")
        config = container.config()
        assert isinstance(config, Settings)

    def test_create_container_config_values(self):
        container = create_container()
        config = container.config()
        assert config.app_name == "AvatarFlow"

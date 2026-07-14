from dependency_injector import containers, providers

from app.config.settings import Settings, get_settings


class ApplicationContainer(containers.DeclarativeContainer):
    config: providers.Singleton[Settings] = providers.Singleton(get_settings)


def create_container() -> ApplicationContainer:
    container = ApplicationContainer()
    container.wire(packages=["app"])
    return container

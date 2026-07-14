from typing import Any

from app.providers.base import Provider
from app.providers.exceptions import ProviderConfigurationError
from app.providers.registry import ProviderRegistry
from app.providers.types import ProviderType


class ProviderFactory:
    """Creates provider instances using the registry for class resolution."""

    def __init__(self, registry: ProviderRegistry) -> None:
        self._registry = registry

    @property
    def registry(self) -> ProviderRegistry:
        return self._registry

    def create(
        self,
        provider_type: ProviderType,
        name: str | None = None,
        config: dict[str, Any] | None = None,
    ) -> Provider:
        provider_class = self._registry.resolve(provider_type, name)

        if not issubclass(provider_class, Provider):
            raise ProviderConfigurationError(
                f"Class '{provider_class.__name__}' does not implement Provider interface"
            )

        resolved_config = config or {}

        try:
            instance = provider_class(**resolved_config)
        except Exception as exc:
            raise ProviderConfigurationError(
                f"Failed to instantiate provider '{provider_class.__name__}': {exc}"
            ) from exc

        meta = instance.metadata()
        if meta.provider_type != provider_type:
            raise ProviderConfigurationError(
                f"Provider metadata type '{meta.provider_type.value}' does not match requested type '{provider_type.value}'"
            )
        if not meta.capabilities:
            raise ProviderConfigurationError(
                f"Provider '{meta.provider_id}' must declare at least one capability"
            )

        return instance

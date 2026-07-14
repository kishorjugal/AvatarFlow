from abc import ABC, abstractmethod

from app.providers.metadata import ProviderCapability, ProviderHealth, ProviderMetadata


class Provider(ABC):
    @abstractmethod
    async def initialize(self) -> None:
        """Prepare the provider for use (load models, create clients)."""

    @abstractmethod
    async def shutdown(self) -> None:
        """Release provider resources (close connections, free memory)."""

    @abstractmethod
    async def health(self) -> ProviderHealth:
        """Return current health status of the provider."""

    @abstractmethod
    def metadata(self) -> ProviderMetadata:
        """Return provider metadata (name, version, capabilities, etc.)."""

    @abstractmethod
    async def validate(self) -> bool:
        """Check provider preconditions before use."""

    def name(self) -> str:
        return self.metadata().provider_id

    def version(self) -> str:
        return self.metadata().version

    def capabilities(self) -> list[ProviderCapability]:
        return self.metadata().capabilities

    def __repr__(self) -> str:
        meta = self.metadata()
        return f"{type(self).__name__}(name={meta.provider_id!r}, type={meta.provider_type.value!r})"

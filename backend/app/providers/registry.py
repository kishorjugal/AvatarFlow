from __future__ import annotations

from app.providers.base import Provider
from app.providers.exceptions import (
    ProviderAlreadyRegisteredError,
    ProviderNotFoundError,
)
from app.providers.metadata import ProviderMetadata
from app.providers.types import CapabilityType, ProviderType


class _RegistryEntry:
    def __init__(self, provider_class: type[Provider], metadata: ProviderMetadata) -> None:
        self.provider_class = provider_class
        self.metadata = metadata


class ProviderRegistry:
    """Thread-safe registry of provider classes indexed by (type, name)."""

    def __init__(self) -> None:
        self._entries: dict[tuple[ProviderType, str], _RegistryEntry] = {}

    def register(
        self,
        provider_type: ProviderType,
        name: str,
        provider_class: type[Provider],
        metadata: ProviderMetadata | None = None,
    ) -> None:
        key = (provider_type, name)
        if key in self._entries:
            raise ProviderAlreadyRegisteredError(
                f"Provider '{name}' of type '{provider_type.value}' is already registered"
            )
        if metadata is None:
            metadata = ProviderMetadata(
                provider_id=name,
                display_name=name,
                description="",
                author="",
                version="0.0.0",
                provider_type=provider_type,
            )
        self._entries[key] = _RegistryEntry(provider_class=provider_class, metadata=metadata)

    def unregister(self, provider_type: ProviderType, name: str) -> None:
        key = (provider_type, name)
        if key not in self._entries:
            raise ProviderNotFoundError(
                f"Provider '{name}' of type '{provider_type.value}' is not registered"
            )
        del self._entries[key]

    def resolve(
        self,
        provider_type: ProviderType,
        name: str | None = None,
    ) -> type[Provider]:
        if name is not None:
            key = (provider_type, name)
            if key not in self._entries:
                raise ProviderNotFoundError(
                    f"Provider '{name}' of type '{provider_type.value}' is not registered"
                )
            return self._entries[key].provider_class

        matching = [
            v.provider_class for k, v in self._entries.items() if k[0] == provider_type
        ]
        if not matching:
            raise ProviderNotFoundError(
                f"No provider registered for type '{provider_type.value}'"
            )
        return matching[0]

    def resolve_by_type(self, provider_type: ProviderType) -> list[type[Provider]]:
        return [
            v.provider_class for k, v in self._entries.items() if k[0] == provider_type
        ]

    def resolve_by_capability(self, capability_type: CapabilityType) -> list[type[Provider]]:
        return [
            v.provider_class
            for v in self._entries.values()
            if any(c.capability_type == capability_type for c in v.metadata.capabilities)
        ]

    def list(
        self,
        provider_type: ProviderType | None = None,
    ) -> list[ProviderMetadata]:
        if provider_type is None:
            return [e.metadata for e in self._entries.values()]
        return [
            e.metadata for k, e in self._entries.items() if k[0] == provider_type
        ]

    def exists(self, provider_type: ProviderType, name: str) -> bool:
        return (provider_type, name) in self._entries

    def clear(self) -> None:
        self._entries.clear()

    def health_report(self) -> dict[str, list[dict[str, str | bool]]]:
        result: dict[str, list[dict[str, str | bool]]] = {}
        for k, e in self._entries.items():
            type_key = k[0].value
            if type_key not in result:
                result[type_key] = []
            result[type_key].append({
                "name": e.metadata.provider_id,
                "version": e.metadata.version,
                "registered": True,
            })
        return result

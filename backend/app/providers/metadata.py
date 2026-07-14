from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any

from app.providers.types import CapabilityType, HealthStatus, ProviderType


@dataclass
class ProviderCapability:
    capability_type: CapabilityType
    enabled: bool = True
    models: list[str] = field(default_factory=list)
    languages: list[str] = field(default_factory=list)
    formats: list[str] = field(default_factory=list)
    resolutions: list[str] = field(default_factory=list)
    supports_streaming: bool = False
    supports_batch: bool = False
    supports_offline: bool = False
    parameters: dict[str, Any] = field(default_factory=dict)


@dataclass
class ProviderMetadata:
    provider_id: str
    display_name: str
    description: str
    author: str
    version: str
    provider_type: ProviderType
    license: str = ""
    homepage: str = ""
    documentation: str = ""
    tags: list[str] = field(default_factory=list)
    dependencies: list[str] = field(default_factory=list)
    supported_platforms: list[str] = field(default_factory=list)
    capabilities: list[ProviderCapability] = field(default_factory=list)


@dataclass
class ProviderHealth:
    status: HealthStatus = HealthStatus.HEALTHY
    latency: float = 0.0
    available: bool = True
    initialized: bool = False
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    timestamp: datetime = field(default_factory=lambda: datetime.now(tz=UTC))
    message: str = ""
    details: dict[str, Any] = field(default_factory=dict)

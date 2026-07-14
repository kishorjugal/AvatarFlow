from datetime import UTC, datetime

from app.providers.metadata import ProviderCapability, ProviderHealth, ProviderMetadata
from app.providers.types import CapabilityType, HealthStatus, ProviderType


class TestProviderCapability:
    def test_minimal_creation(self):
        cap = ProviderCapability(capability_type=CapabilityType.TEXT_GENERATION)
        assert cap.capability_type == CapabilityType.TEXT_GENERATION
        assert cap.enabled is True
        assert cap.models == []
        assert cap.languages == []
        assert cap.formats == []
        assert cap.resolutions == []
        assert cap.supports_streaming is False
        assert cap.supports_batch is False
        assert cap.supports_offline is False
        assert cap.parameters == {}

    def test_with_all_fields(self):
        cap = ProviderCapability(
            capability_type=CapabilityType.IMAGE_GENERATION,
            enabled=True,
            models=["sdxl"],
            languages=["en"],
            formats=["png", "jpg"],
            resolutions=["1024x1024"],
            supports_streaming=False,
            supports_batch=True,
            supports_offline=True,
        )
        assert cap.capability_type == CapabilityType.IMAGE_GENERATION
        assert "sdxl" in cap.models
        assert "png" in cap.formats
        assert cap.supports_batch is True

    def test_all_capability_types(self):
        for ctype in CapabilityType:
            cap = ProviderCapability(capability_type=ctype)
            assert cap.capability_type == ctype

    def test_enabled_default(self):
        cap = ProviderCapability(capability_type=CapabilityType.RENDERING)
        assert cap.enabled is True

    def test_enabled_false(self):
        cap = ProviderCapability(capability_type=CapabilityType.VOICE_GENERATION, enabled=False)
        assert cap.enabled is False


class TestProviderMetadata:
    def test_minimal_creation(self):
        meta = ProviderMetadata(
            provider_id="test-provider",
            display_name="Test Provider",
            description="A test provider",
            author="Test Author",
            version="1.0.0",
            provider_type=ProviderType.LLM,
        )
        assert meta.provider_id == "test-provider"
        assert meta.display_name == "Test Provider"
        assert meta.version == "1.0.0"
        assert meta.provider_type == ProviderType.LLM
        assert meta.capabilities == []
        assert meta.license == ""
        assert meta.homepage == ""
        assert meta.documentation == ""
        assert meta.tags == []
        assert meta.dependencies == []
        assert meta.supported_platforms == []

    def test_with_all_fields(self):
        caps = [ProviderCapability(capability_type=CapabilityType.TEXT_GENERATION)]
        meta = ProviderMetadata(
            provider_id="full-provider",
            display_name="Full Provider",
            description="A complete provider",
            author="AvatarFlow Team",
            version="2.0.0",
            provider_type=ProviderType.IMAGE,
            license="MIT",
            homepage="https://example.com",
            documentation="https://docs.example.com",
            tags=["image", "test"],
            dependencies=["torch", "diffusers"],
            supported_platforms=["windows", "linux"],
            capabilities=caps,
        )
        assert meta.capabilities == caps
        assert meta.license == "MIT"
        assert meta.homepage == "https://example.com"
        assert meta.documentation == "https://docs.example.com"
        assert "image" in meta.tags
        assert "torch" in meta.dependencies
        assert "windows" in meta.supported_platforms

    def test_immutable_defaults(self):
        meta1 = ProviderMetadata(
            provider_id="a", display_name="A", description="", author="",
            version="1", provider_type=ProviderType.LLM,
        )
        meta2 = ProviderMetadata(
            provider_id="b", display_name="B", description="", author="",
            version="1", provider_type=ProviderType.LLM,
        )
        meta1.tags.append("extra")
        assert len(meta2.tags) == 0

    def test_repr_contains_id(self):
        meta = ProviderMetadata(
            provider_id="my-provider", display_name="My Provider", description="",
            author="", version="1", provider_type=ProviderType.LLM,
        )
        assert "my-provider" in repr(meta)


class TestProviderHealth:
    def test_minimal_creation(self):
        health = ProviderHealth()
        assert health.status == HealthStatus.HEALTHY
        assert health.latency == 0.0
        assert health.available is True
        assert health.initialized is False
        assert health.errors == []
        assert health.warnings == []
        assert isinstance(health.timestamp, datetime)
        assert health.message == ""
        assert health.details == {}

    def test_unhealthy(self):
        health = ProviderHealth(
            status=HealthStatus.UNHEALTHY,
            available=False,
            initialized=False,
            errors=["connection refused"],
        )
        assert health.status == HealthStatus.UNHEALTHY
        assert health.available is False
        assert "connection refused" in health.errors

    def test_degraded(self):
        health = ProviderHealth(
            status=HealthStatus.DEGRADED,
            available=True,
            initialized=True,
            warnings=["high latency"],
            latency=950.0,
        )
        assert health.status == HealthStatus.DEGRADED
        assert health.warnings == ["high latency"]
        assert health.latency == 950.0

    def test_with_warnings(self):
        health = ProviderHealth(
            status=HealthStatus.HEALTHY,
            initialized=True,
            warnings=["model not cached"],
        )
        assert "model not cached" in health.warnings
        assert health.initialized is True

    def test_timestamp_defaults_to_now(self):
        before = datetime.now(tz=UTC)
        health = ProviderHealth()
        after = datetime.now(tz=UTC)
        assert before <= health.timestamp <= after

    def test_all_status_values(self):
        for status in HealthStatus:
            health = ProviderHealth(status=status)
            assert health.status == status

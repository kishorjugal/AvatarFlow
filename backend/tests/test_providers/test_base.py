import pytest
from app.providers.types import CapabilityType, HealthStatus, ProviderType

from tests.test_providers.fake_providers import (
    FakeImageProvider,
    FakeLLMProvider,
    FakeRendererProvider,
    FakeSubtitleProvider,
    FakeVoiceProvider,
)


class TestProviderType:
    def test_enum_values(self):
        assert ProviderType.LLM.value == "llm"
        assert ProviderType.IMAGE.value == "image"
        assert ProviderType.VOICE.value == "voice"
        assert ProviderType.SUBTITLE.value == "subtitle"
        assert ProviderType.RENDERER.value == "renderer"

    def test_enum_members(self):
        assert len(ProviderType) == 5


class TestCapabilityType:
    def test_values(self):
        assert CapabilityType.TEXT_GENERATION.value == "text_generation"
        assert CapabilityType.IMAGE_GENERATION.value == "image_generation"
        assert CapabilityType.VOICE_GENERATION.value == "voice_generation"
        assert CapabilityType.SUBTITLE_GENERATION.value == "subtitle_generation"
        assert CapabilityType.RENDERING.value == "rendering"

    def test_members(self):
        assert len(CapabilityType) == 5


class TestHealthStatus:
    def test_values(self):
        assert HealthStatus.HEALTHY.value == "healthy"
        assert HealthStatus.DEGRADED.value == "degraded"
        assert HealthStatus.UNHEALTHY.value == "unhealthy"

    def test_members(self):
        assert len(HealthStatus) == 3


class TestProviderInterface:
    @pytest.mark.parametrize(
        "provider",
        [
            FakeLLMProvider(),
            FakeImageProvider(),
            FakeVoiceProvider(),
            FakeSubtitleProvider(),
            FakeRendererProvider(),
        ],
    )
    async def test_providers_expose_name(self, provider):
        name = provider.name()
        assert isinstance(name, str)
        assert len(name) > 0

    @pytest.mark.parametrize(
        "provider",
        [
            FakeLLMProvider(),
            FakeImageProvider(),
            FakeVoiceProvider(),
            FakeSubtitleProvider(),
            FakeRendererProvider(),
        ],
    )
    async def test_providers_expose_version(self, provider):
        version = provider.version()
        assert isinstance(version, str)
        assert len(version) > 0

    @pytest.mark.parametrize(
        "provider",
        [
            FakeLLMProvider(),
            FakeImageProvider(),
            FakeVoiceProvider(),
            FakeSubtitleProvider(),
            FakeRendererProvider(),
        ],
    )
    async def test_providers_expose_metadata(self, provider):
        meta = provider.metadata()
        assert meta.provider_id == provider.name()
        assert meta.version == provider.version()

    @pytest.mark.parametrize(
        "provider",
        [
            FakeLLMProvider(),
            FakeImageProvider(),
            FakeVoiceProvider(),
            FakeSubtitleProvider(),
            FakeRendererProvider(),
        ],
    )
    async def test_providers_expose_capabilities(self, provider):
        caps = provider.capabilities()
        assert isinstance(caps, list)
        assert len(caps) > 0
        for c in caps:
            assert hasattr(c, "capability_type")
            assert hasattr(c, "enabled")
            assert hasattr(c, "models")
            assert hasattr(c, "languages")
            assert hasattr(c, "formats")
            assert hasattr(c, "resolutions")
            assert hasattr(c, "supports_streaming")
            assert hasattr(c, "supports_batch")
            assert hasattr(c, "supports_offline")

    @pytest.mark.parametrize(
        "provider",
        [
            FakeLLMProvider(),
            FakeImageProvider(),
            FakeVoiceProvider(),
            FakeSubtitleProvider(),
            FakeRendererProvider(),
        ],
    )
    async def test_providers_can_initialize_and_shutdown(self, provider):
        assert not provider._initialized
        await provider.initialize()
        assert provider._initialized
        await provider.shutdown()
        assert not provider._initialized

    @pytest.mark.parametrize(
        "provider",
        [
            FakeLLMProvider(),
            FakeImageProvider(),
            FakeVoiceProvider(),
            FakeSubtitleProvider(),
            FakeRendererProvider(),
        ],
    )
    async def test_providers_can_report_health(self, provider):
        await provider.initialize()
        health = await provider.health()
        assert hasattr(health, "status")
        assert hasattr(health, "latency")
        assert hasattr(health, "available")
        assert hasattr(health, "initialized")
        assert hasattr(health, "errors")
        assert hasattr(health, "warnings")
        assert hasattr(health, "timestamp")
        assert health.status == HealthStatus.HEALTHY
        await provider.shutdown()

    @pytest.mark.parametrize(
        "provider",
        [
            FakeLLMProvider(),
            FakeImageProvider(),
            FakeVoiceProvider(),
            FakeSubtitleProvider(),
            FakeRendererProvider(),
        ],
    )
    async def test_providers_can_validate(self, provider):
        assert await provider.validate() is False
        await provider.initialize()
        assert await provider.validate() is True
        await provider.shutdown()
        assert await provider.validate() is False

    @pytest.mark.parametrize(
        "provider",
        [
            FakeLLMProvider(),
            FakeImageProvider(),
            FakeVoiceProvider(),
            FakeSubtitleProvider(),
            FakeRendererProvider(),
        ],
    )
    async def test_provider_repr(self, provider):
        rep = repr(provider)
        assert provider.metadata().provider_id in rep
        assert provider.metadata().provider_type.value in rep


class TestProviderHealthStates:
    async def test_fail_initialize(self):
        provider = FakeLLMProvider(fail_initialize=True)
        with pytest.raises(RuntimeError, match="Fake init failure"):
            await provider.initialize()

    async def test_unhealthy(self):
        provider = FakeLLMProvider(fail_health=True)
        await provider.initialize()
        health = await provider.health()
        assert health.status == HealthStatus.UNHEALTHY
        assert "unhealthy" in health.message
        await provider.shutdown()

    async def test_validate_after_fail_health(self):
        provider = FakeLLMProvider(fail_health=True)
        await provider.initialize()
        assert await provider.validate() is False
        await provider.shutdown()

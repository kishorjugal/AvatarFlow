import pytest
from app.providers.base import Provider
from app.providers.exceptions import ProviderConfigurationError, ProviderNotFoundError
from app.providers.factory import ProviderFactory
from app.providers.metadata import ProviderCapability, ProviderMetadata
from app.providers.registry import ProviderRegistry
from app.providers.types import CapabilityType, ProviderType

from tests.test_providers.fake_providers import (
    FakeImageProvider,
    FakeLLMProvider,
    FakeRendererProvider,
    FakeSubtitleProvider,
    FakeVoiceProvider,
)


@pytest.fixture
def registry():
    r = ProviderRegistry()
    r.register(
        ProviderType.LLM, "fake-llm", FakeLLMProvider,
        metadata=ProviderMetadata(
            provider_id="fake-llm", display_name="Fake LLM", description="",
            author="", version="1.0.0", provider_type=ProviderType.LLM,
            capabilities=[ProviderCapability(capability_type=CapabilityType.TEXT_GENERATION)],
        ),
    )
    r.register(
        ProviderType.IMAGE, "fake-image", FakeImageProvider,
        metadata=ProviderMetadata(
            provider_id="fake-image", display_name="Fake Image", description="",
            author="", version="1.0.0", provider_type=ProviderType.IMAGE,
            capabilities=[ProviderCapability(capability_type=CapabilityType.IMAGE_GENERATION)],
        ),
    )
    r.register(
        ProviderType.VOICE, "fake-voice", FakeVoiceProvider,
        metadata=ProviderMetadata(
            provider_id="fake-voice", display_name="Fake Voice", description="",
            author="", version="1.0.0", provider_type=ProviderType.VOICE,
            capabilities=[ProviderCapability(capability_type=CapabilityType.VOICE_GENERATION)],
        ),
    )
    r.register(
        ProviderType.SUBTITLE, "fake-subtitle", FakeSubtitleProvider,
        metadata=ProviderMetadata(
            provider_id="fake-subtitle", display_name="Fake Subtitle", description="",
            author="", version="1.0.0", provider_type=ProviderType.SUBTITLE,
            capabilities=[ProviderCapability(capability_type=CapabilityType.SUBTITLE_GENERATION)],
        ),
    )
    r.register(
        ProviderType.RENDERER, "fake-renderer", FakeRendererProvider,
        metadata=ProviderMetadata(
            provider_id="fake-renderer", display_name="Fake Renderer", description="",
            author="", version="1.0.0", provider_type=ProviderType.RENDERER,
            capabilities=[ProviderCapability(capability_type=CapabilityType.RENDERING)],
        ),
    )
    return r


@pytest.fixture
def factory(registry):
    return ProviderFactory(registry=registry)


class TestProviderFactory:
    def test_create_by_type_default(self, factory):
        provider = factory.create(ProviderType.LLM)
        assert isinstance(provider, FakeLLMProvider)

    def test_create_by_name(self, factory):
        provider = factory.create(ProviderType.IMAGE, name="fake-image")
        assert isinstance(provider, FakeImageProvider)

    def test_create_with_config(self, factory):
        provider = factory.create(ProviderType.VOICE, name="fake-voice", config={"fail_initialize": True})
        assert isinstance(provider, FakeVoiceProvider)
        assert provider._fail_initialize is True

    def test_create_nonexistent_type_raises(self):
        empty_registry = ProviderRegistry()
        empty_factory = ProviderFactory(registry=empty_registry)
        with pytest.raises(ProviderNotFoundError):
            empty_factory.create(ProviderType.LLM)

    def test_create_nonexistent_name_raises(self, factory):
        with pytest.raises(ProviderNotFoundError):
            factory.create(ProviderType.LLM, name="nonexistent")

    def test_factory_has_registry_property(self, factory, registry):
        assert factory.registry is registry

    @pytest.mark.parametrize(
        ("provider_type", "name", "expected_class"),
        [
            (ProviderType.LLM, "fake-llm", FakeLLMProvider),
            (ProviderType.IMAGE, "fake-image", FakeImageProvider),
            (ProviderType.VOICE, "fake-voice", FakeVoiceProvider),
            (ProviderType.SUBTITLE, "fake-subtitle", FakeSubtitleProvider),
            (ProviderType.RENDERER, "fake-renderer", FakeRendererProvider),
        ],
    )
    def test_create_all_provider_types(self, factory, provider_type, name, expected_class):
        provider = factory.create(provider_type, name=name)
        assert isinstance(provider, expected_class)


class TestProviderFactoryValidation:
    def test_rejects_class_not_implementing_provider(self, factory):
        class NotAProvider:
            pass

        factory.registry.register(ProviderType.LLM, "not-provider", NotAProvider)  # type: ignore[arg-type]
        with pytest.raises(ProviderConfigurationError, match="does not implement Provider"):
            factory.create(ProviderType.LLM, name="not-provider")

    def test_rejects_class_that_raises_on_init(self, factory):
        class BrokenProvider(Provider):
            def __init__(self):
                raise ValueError("broken")

            async def initialize(self):
                pass
            async def shutdown(self):
                pass
            async def health(self):
                from app.providers.metadata import ProviderHealth
                return ProviderHealth()
            def metadata(self):
                return ProviderMetadata(
                    provider_id="broken", display_name="Broken", description="",
                    author="", version="1", provider_type=ProviderType.LLM,
                    capabilities=[ProviderCapability(capability_type=CapabilityType.TEXT_GENERATION)],
                )
            async def validate(self):
                return True

        factory.registry.register(ProviderType.LLM, "broken", BrokenProvider)
        with pytest.raises(ProviderConfigurationError, match="Failed to instantiate"):
            factory.create(ProviderType.LLM, name="broken")

    def test_rejects_type_mismatch_in_metadata(self, factory):
        class TypeMismatchProvider(Provider):
            async def initialize(self):
                pass
            async def shutdown(self):
                pass
            async def health(self):
                from app.providers.metadata import ProviderHealth
                return ProviderHealth()
            def metadata(self):
                return ProviderMetadata(
                    provider_id="mismatch", display_name="Mismatch", description="",
                    author="", version="1", provider_type=ProviderType.IMAGE,
                    capabilities=[ProviderCapability(capability_type=CapabilityType.IMAGE_GENERATION)],
                )
            async def validate(self):
                return True

        factory.registry.register(ProviderType.LLM, "mismatch", TypeMismatchProvider)
        with pytest.raises(ProviderConfigurationError, match="does not match requested type"):
            factory.create(ProviderType.LLM, name="mismatch")

    def test_rejects_no_capabilities(self, factory):
        class NoCapProvider(Provider):
            async def initialize(self):
                pass
            async def shutdown(self):
                pass
            async def health(self):
                from app.providers.metadata import ProviderHealth
                return ProviderHealth()
            def metadata(self):
                return ProviderMetadata(
                    provider_id="no-caps", display_name="No Caps", description="",
                    author="", version="1", provider_type=ProviderType.LLM,
                )
            async def validate(self):
                return True

        factory.registry.register(ProviderType.LLM, "no-caps", NoCapProvider)
        with pytest.raises(ProviderConfigurationError, match="must declare at least one capability"):
            factory.create(ProviderType.LLM, name="no-caps")

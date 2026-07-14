import pytest
from app.providers.exceptions import (
    ProviderAlreadyRegisteredError,
    ProviderNotFoundError,
)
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
    return ProviderRegistry()


def _make_meta(
    provider_id: str,
    provider_type: ProviderType,
    capability_type: CapabilityType | None = None,
) -> ProviderMetadata:
    caps = []
    if capability_type:
        caps = [ProviderCapability(capability_type=capability_type)]
    return ProviderMetadata(
        provider_id=provider_id,
        display_name=provider_id,
        description="",
        author="",
        version="1.0.0",
        provider_type=provider_type,
        capabilities=caps,
    )


class TestRegistryRegister:
    def test_register_provider(self, registry):
        registry.register(ProviderType.LLM, "test-llm", FakeLLMProvider,
                          metadata=_make_meta("test-llm", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        assert registry.exists(ProviderType.LLM, "test-llm") is True

    def test_register_duplicate_raises(self, registry):
        registry.register(ProviderType.LLM, "test-llm", FakeLLMProvider,
                          metadata=_make_meta("test-llm", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        with pytest.raises(ProviderAlreadyRegisteredError):
            registry.register(ProviderType.LLM, "test-llm", FakeLLMProvider,
                              metadata=_make_meta("test-llm", ProviderType.LLM, CapabilityType.TEXT_GENERATION))

    def test_register_same_name_different_type(self, registry):
        registry.register(ProviderType.LLM, "test", FakeLLMProvider,
                          metadata=_make_meta("test", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.IMAGE, "test", FakeImageProvider,
                          metadata=_make_meta("test", ProviderType.IMAGE, CapabilityType.IMAGE_GENERATION))
        assert registry.exists(ProviderType.LLM, "test") is True
        assert registry.exists(ProviderType.IMAGE, "test") is True

    def test_register_with_explicit_metadata(self, registry):
        meta = _make_meta("custom-llm", ProviderType.LLM, CapabilityType.TEXT_GENERATION)
        registry.register(ProviderType.LLM, "custom-llm", FakeLLMProvider, metadata=meta)
        assert registry.exists(ProviderType.LLM, "custom-llm") is True

    def test_register_auto_generates_metadata(self, registry):
        registry.register(ProviderType.VOICE, "auto-voice", FakeVoiceProvider)
        meta_list = registry.list(ProviderType.VOICE)
        assert len(meta_list) == 1
        assert meta_list[0].provider_id == "auto-voice"


class TestRegistryUnregister:
    def test_unregister_existing(self, registry):
        registry.register(ProviderType.LLM, "test-llm", FakeLLMProvider,
                          metadata=_make_meta("test-llm", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.unregister(ProviderType.LLM, "test-llm")
        assert registry.exists(ProviderType.LLM, "test-llm") is False

    def test_unregister_nonexistent_raises(self, registry):
        with pytest.raises(ProviderNotFoundError):
            registry.unregister(ProviderType.LLM, "nonexistent")


class TestRegistryResolve:
    def test_resolve_by_name(self, registry):
        registry.register(ProviderType.LLM, "test-llm", FakeLLMProvider,
                          metadata=_make_meta("test-llm", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        cls = registry.resolve(ProviderType.LLM, "test-llm")
        assert cls is FakeLLMProvider

    def test_resolve_default_returns_first(self, registry):
        registry.register(ProviderType.LLM, "llm-a", FakeLLMProvider,
                          metadata=_make_meta("llm-a", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.LLM, "llm-b", FakeLLMProvider,
                          metadata=_make_meta("llm-b", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        cls = registry.resolve(ProviderType.LLM)
        assert cls is FakeLLMProvider

    def test_resolve_default_no_providers_raises(self, registry):
        with pytest.raises(ProviderNotFoundError, match="No provider registered"):
            registry.resolve(ProviderType.LLM)

    def test_resolve_nonexistent_name_raises(self, registry):
        registry.register(ProviderType.LLM, "test-llm", FakeLLMProvider,
                          metadata=_make_meta("test-llm", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        with pytest.raises(ProviderNotFoundError, match="not registered"):
            registry.resolve(ProviderType.LLM, "nonexistent")


class TestRegistryResolveByType:
    def test_resolve_by_type_returns_list(self, registry):
        registry.register(ProviderType.LLM, "llm-a", FakeLLMProvider,
                          metadata=_make_meta("llm-a", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.LLM, "llm-b", FakeLLMProvider,
                          metadata=_make_meta("llm-b", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        result = registry.resolve_by_type(ProviderType.LLM)
        assert len(result) == 2
        assert FakeLLMProvider in result

    def test_resolve_by_type_empty(self, registry):
        assert registry.resolve_by_type(ProviderType.IMAGE) == []


class TestRegistryResolveByCapability:
    def test_resolve_by_capability(self, registry):
        registry.register(ProviderType.LLM, "llm-1", FakeLLMProvider,
                          metadata=_make_meta("llm-1", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.IMAGE, "img-1", FakeImageProvider,
                          metadata=_make_meta("img-1", ProviderType.IMAGE, CapabilityType.IMAGE_GENERATION))
        result = registry.resolve_by_capability(CapabilityType.TEXT_GENERATION)
        assert len(result) == 1
        assert result[0] is FakeLLMProvider

    def test_resolve_by_capability_multiple(self, registry):
        registry.register(ProviderType.LLM, "llm-1", FakeLLMProvider,
                          metadata=_make_meta("llm-1", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.LLM, "llm-2", FakeLLMProvider,
                          metadata=_make_meta("llm-2", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        result = registry.resolve_by_capability(CapabilityType.TEXT_GENERATION)
        assert len(result) == 2

    def test_resolve_by_capability_none(self, registry):
        registry.register(ProviderType.LLM, "llm-1", FakeLLMProvider,
                          metadata=_make_meta("llm-1", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        result = registry.resolve_by_capability(CapabilityType.RENDERING)
        assert result == []

    def test_resolve_by_capability_empty_registry(self, registry):
        assert registry.resolve_by_capability(CapabilityType.VOICE_GENERATION) == []


class TestRegistryList:
    def test_list_all(self, registry):
        registry.register(ProviderType.LLM, "llm-1", FakeLLMProvider,
                          metadata=_make_meta("llm-1", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.IMAGE, "img-1", FakeImageProvider,
                          metadata=_make_meta("img-1", ProviderType.IMAGE, CapabilityType.IMAGE_GENERATION))
        all_meta = registry.list()
        assert len(all_meta) == 2

    def test_list_by_type(self, registry):
        registry.register(ProviderType.LLM, "llm-1", FakeLLMProvider,
                          metadata=_make_meta("llm-1", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.LLM, "llm-2", FakeLLMProvider,
                          metadata=_make_meta("llm-2", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.IMAGE, "img-1", FakeImageProvider,
                          metadata=_make_meta("img-1", ProviderType.IMAGE, CapabilityType.IMAGE_GENERATION))
        llm_meta = registry.list(ProviderType.LLM)
        assert len(llm_meta) == 2
        img_meta = registry.list(ProviderType.IMAGE)
        assert len(img_meta) == 1

    def test_list_empty(self, registry):
        assert registry.list() == []
        assert registry.list(ProviderType.LLM) == []

    def test_list_returns_metadata_objects(self, registry):
        registry.register(ProviderType.RENDERER, "rend-1", FakeRendererProvider,
                          metadata=_make_meta("rend-1", ProviderType.RENDERER, CapabilityType.RENDERING))
        meta_list = registry.list(ProviderType.RENDERER)
        assert all(isinstance(m, ProviderMetadata) for m in meta_list)


class TestRegistryExists:
    def test_exists_true(self, registry):
        registry.register(ProviderType.LLM, "test-llm", FakeLLMProvider,
                          metadata=_make_meta("test-llm", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        assert registry.exists(ProviderType.LLM, "test-llm") is True

    def test_exists_false(self, registry):
        assert registry.exists(ProviderType.LLM, "nonexistent") is False

    def test_exists_after_unregister(self, registry):
        registry.register(ProviderType.LLM, "test-llm", FakeLLMProvider,
                          metadata=_make_meta("test-llm", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.unregister(ProviderType.LLM, "test-llm")
        assert registry.exists(ProviderType.LLM, "test-llm") is False


class TestRegistryClear:
    def test_clear_removes_all(self, registry):
        registry.register(ProviderType.LLM, "llm-1", FakeLLMProvider,
                          metadata=_make_meta("llm-1", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.IMAGE, "img-1", FakeImageProvider,
                          metadata=_make_meta("img-1", ProviderType.IMAGE, CapabilityType.IMAGE_GENERATION))
        registry.clear()
        assert registry.list() == []


class TestRegistryHealthReport:
    def test_health_report_empty(self, registry):
        report = registry.health_report()
        assert report == {}

    def test_health_report_with_providers(self, registry):
        registry.register(ProviderType.LLM, "llm-1", FakeLLMProvider,
                          metadata=_make_meta("llm-1", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.IMAGE, "img-1", FakeImageProvider,
                          metadata=_make_meta("img-1", ProviderType.IMAGE, CapabilityType.IMAGE_GENERATION))
        report = registry.health_report()
        assert "llm" in report
        assert "image" in report
        assert len(report["llm"]) == 1
        assert report["llm"][0]["name"] == "llm-1"

    def test_health_report_after_unregister(self, registry):
        registry.register(ProviderType.LLM, "llm-1", FakeLLMProvider,
                          metadata=_make_meta("llm-1", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.unregister(ProviderType.LLM, "llm-1")
        report = registry.health_report()
        assert "llm" not in report


class TestRegistryFullLifecycle:
    def test_register_resolve_unregister(self, registry):
        registry.register(ProviderType.VOICE, "my-voice", FakeVoiceProvider,
                          metadata=_make_meta("my-voice", ProviderType.VOICE, CapabilityType.VOICE_GENERATION))
        assert registry.exists(ProviderType.VOICE, "my-voice") is True
        cls = registry.resolve(ProviderType.VOICE, "my-voice")
        assert cls is FakeVoiceProvider
        registry.unregister(ProviderType.VOICE, "my-voice")
        assert registry.exists(ProviderType.VOICE, "my-voice") is False

    def test_multiple_types_independent(self, registry):
        registry.register(ProviderType.LLM, "llm", FakeLLMProvider,
                          metadata=_make_meta("llm", ProviderType.LLM, CapabilityType.TEXT_GENERATION))
        registry.register(ProviderType.IMAGE, "img", FakeImageProvider,
                          metadata=_make_meta("img", ProviderType.IMAGE, CapabilityType.IMAGE_GENERATION))
        registry.register(ProviderType.VOICE, "voice", FakeVoiceProvider,
                          metadata=_make_meta("voice", ProviderType.VOICE, CapabilityType.VOICE_GENERATION))
        registry.register(ProviderType.SUBTITLE, "sub", FakeSubtitleProvider,
                          metadata=_make_meta("sub", ProviderType.SUBTITLE, CapabilityType.SUBTITLE_GENERATION))
        registry.register(ProviderType.RENDERER, "rend", FakeRendererProvider,
                          metadata=_make_meta("rend", ProviderType.RENDERER, CapabilityType.RENDERING))
        assert len(registry.list()) == 5
        assert len(registry.list(ProviderType.LLM)) == 1
        registry.unregister(ProviderType.LLM, "llm")
        assert len(registry.list()) == 4

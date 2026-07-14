from datetime import UTC, datetime
from typing import Any

from app.providers.interfaces.image import ImageProvider
from app.providers.interfaces.llm import LLMProvider
from app.providers.interfaces.renderer import RendererProvider
from app.providers.interfaces.subtitle import SubtitleProvider
from app.providers.interfaces.voice import VoiceProvider
from app.providers.metadata import ProviderCapability, ProviderHealth, ProviderMetadata
from app.providers.types import CapabilityType, HealthStatus, ProviderType


class FakeLLMProvider(LLMProvider):
    def __init__(self, fail_initialize: bool = False, fail_health: bool = False) -> None:
        self._initialized = False
        self._fail_initialize = fail_initialize
        self._fail_health = fail_health

    async def initialize(self) -> None:
        if self._fail_initialize:
            raise RuntimeError("Fake init failure")
        self._initialized = True

    async def shutdown(self) -> None:
        self._initialized = False

    async def health(self) -> ProviderHealth:
        return ProviderHealth(
            status=HealthStatus.UNHEALTHY if self._fail_health else HealthStatus.HEALTHY,
            available=not self._fail_health,
            initialized=self._initialized,
            latency=1.0,
            message="ok" if not self._fail_health else "unhealthy",
            timestamp=datetime.now(tz=UTC),
            errors=[] if not self._fail_health else ["health check failed"],
        )

    async def validate(self) -> bool:
        return self._initialized and not self._fail_health

    def metadata(self) -> ProviderMetadata:
        return ProviderMetadata(
            provider_id="fake-llm",
            display_name="Fake LLM Provider",
            description="Fake LLM provider for testing",
            author="AvatarFlow",
            version="1.0.0",
            provider_type=ProviderType.LLM,
            homepage="https://example.com/llm",
            documentation="https://example.com/llm/docs",
            tags=["test", "llm", "fake"],
            dependencies=["none"],
            supported_platforms=["windows", "linux", "macos"],
            capabilities=[
                ProviderCapability(
                    capability_type=CapabilityType.TEXT_GENERATION,
                    models=["fake-model"],
                    languages=["en"],
                    formats=["txt"],
                    supports_streaming=True,
                    supports_offline=True,
                ),
            ],
        )

    async def generate_script(self, topic: str, **_kwargs: Any) -> str:
        return f"Fake script about {topic}."

    async def detect_scenes(self, script: str, **_kwargs: Any) -> list[dict[str, Any]]:
        return [{"scene": 1, "text": script}]

    async def generate_prompt(self, scene: dict[str, Any], **_kwargs: Any) -> str:
        return f"Fake prompt for scene {scene.get('scene', 0)}."


class FakeImageProvider(ImageProvider):
    def __init__(self, fail_initialize: bool = False, fail_health: bool = False) -> None:
        self._initialized = False
        self._fail_initialize = fail_initialize
        self._fail_health = fail_health

    async def initialize(self) -> None:
        if self._fail_initialize:
            raise RuntimeError("Fake init failure")
        self._initialized = True

    async def shutdown(self) -> None:
        self._initialized = False

    async def health(self) -> ProviderHealth:
        return ProviderHealth(
            status=HealthStatus.UNHEALTHY if self._fail_health else HealthStatus.HEALTHY,
            available=not self._fail_health,
            initialized=self._initialized,
            latency=2.0,
            message="ok" if not self._fail_health else "unhealthy",
            timestamp=datetime.now(tz=UTC),
        )

    async def validate(self) -> bool:
        return self._initialized and not self._fail_health

    def metadata(self) -> ProviderMetadata:
        return ProviderMetadata(
            provider_id="fake-image",
            display_name="Fake Image Provider",
            description="Fake image provider for testing",
            author="AvatarFlow",
            version="1.0.0",
            provider_type=ProviderType.IMAGE,
            tags=["test", "image", "fake"],
            capabilities=[
                ProviderCapability(
                    capability_type=CapabilityType.IMAGE_GENERATION,
                    models=["fake-image-model"],
                    formats=["png", "jpg"],
                    resolutions=["1024x1024", "512x512"],
                ),
            ],
        )

    async def generate(self, prompt: str, **_kwargs: Any) -> str:
        return f"/fake/path/{hash(prompt)}.png"


class FakeVoiceProvider(VoiceProvider):
    def __init__(self, fail_initialize: bool = False, fail_health: bool = False) -> None:
        self._initialized = False
        self._fail_initialize = fail_initialize
        self._fail_health = fail_health

    async def initialize(self) -> None:
        if self._fail_initialize:
            raise RuntimeError("Fake init failure")
        self._initialized = True

    async def shutdown(self) -> None:
        self._initialized = False

    async def health(self) -> ProviderHealth:
        return ProviderHealth(
            status=HealthStatus.UNHEALTHY if self._fail_health else HealthStatus.HEALTHY,
            available=not self._fail_health,
            initialized=self._initialized,
            latency=0.5,
            message="ok" if not self._fail_health else "unhealthy",
            timestamp=datetime.now(tz=UTC),
        )

    async def validate(self) -> bool:
        return self._initialized and not self._fail_health

    def metadata(self) -> ProviderMetadata:
        return ProviderMetadata(
            provider_id="fake-voice",
            display_name="Fake Voice Provider",
            description="Fake voice provider for testing",
            author="AvatarFlow",
            version="1.0.0",
            provider_type=ProviderType.VOICE,
            tags=["test", "voice", "fake"],
            capabilities=[
                ProviderCapability(
                    capability_type=CapabilityType.VOICE_GENERATION,
                    models=["fake-voice-model"],
                    formats=["wav", "mp3"],
                    languages=["en"],
                ),
            ],
        )

    async def generate(self, text: str, **_kwargs: Any) -> str:
        return f"/fake/path/{hash(text)}.wav"


class FakeSubtitleProvider(SubtitleProvider):
    def __init__(self, fail_initialize: bool = False, fail_health: bool = False) -> None:
        self._initialized = False
        self._fail_initialize = fail_initialize
        self._fail_health = fail_health

    async def initialize(self) -> None:
        if self._fail_initialize:
            raise RuntimeError("Fake init failure")
        self._initialized = True

    async def shutdown(self) -> None:
        self._initialized = False

    async def health(self) -> ProviderHealth:
        return ProviderHealth(
            status=HealthStatus.UNHEALTHY if self._fail_health else HealthStatus.HEALTHY,
            available=not self._fail_health,
            initialized=self._initialized,
            latency=0.3,
            message="ok" if not self._fail_health else "unhealthy",
            timestamp=datetime.now(tz=UTC),
        )

    async def validate(self) -> bool:
        return self._initialized and not self._fail_health

    def metadata(self) -> ProviderMetadata:
        return ProviderMetadata(
            provider_id="fake-subtitle",
            display_name="Fake Subtitle Provider",
            description="Fake subtitle provider for testing",
            author="AvatarFlow",
            version="1.0.0",
            provider_type=ProviderType.SUBTITLE,
            tags=["test", "subtitle", "fake"],
            capabilities=[
                ProviderCapability(
                    capability_type=CapabilityType.SUBTITLE_GENERATION,
                    models=["whisper-fake"],
                    formats=["srt", "vtt"],
                    languages=["en"],
                ),
            ],
        )

    async def generate(self, audio_path: str, _text: str, **_kwargs: Any) -> str:
        return f"/fake/path/{hash(audio_path)}.srt"


class FakeRendererProvider(RendererProvider):
    def __init__(self, fail_initialize: bool = False, fail_health: bool = False) -> None:
        self._initialized = False
        self._fail_initialize = fail_initialize
        self._fail_health = fail_health

    async def initialize(self) -> None:
        if self._fail_initialize:
            raise RuntimeError("Fake init failure")
        self._initialized = True

    async def shutdown(self) -> None:
        self._initialized = False

    async def health(self) -> ProviderHealth:
        return ProviderHealth(
            status=HealthStatus.UNHEALTHY if self._fail_health else HealthStatus.HEALTHY,
            available=not self._fail_health,
            initialized=self._initialized,
            latency=5.0,
            message="ok" if not self._fail_health else "unhealthy",
            timestamp=datetime.now(tz=UTC),
        )

    async def validate(self) -> bool:
        return self._initialized and not self._fail_health

    def metadata(self) -> ProviderMetadata:
        return ProviderMetadata(
            provider_id="fake-renderer",
            display_name="Fake Renderer Provider",
            description="Fake renderer provider for testing",
            author="AvatarFlow",
            version="1.0.0",
            provider_type=ProviderType.RENDERER,
            tags=["test", "renderer", "fake"],
            capabilities=[
                ProviderCapability(
                    capability_type=CapabilityType.RENDERING,
                    formats=["mp4", "avi"],
                    resolutions=["1920x1080", "1280x720"],
                    supports_streaming=True,
                ),
            ],
        )

    async def render(self, _timeline: dict[str, Any], **_kwargs: Any) -> str:
        return "/fake/path/output.mp4"

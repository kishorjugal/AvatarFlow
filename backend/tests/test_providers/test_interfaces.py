import pytest
from app.providers.interfaces import (
    ImageProvider,
    LLMProvider,
    RendererProvider,
    SubtitleProvider,
    VoiceProvider,
)

from tests.test_providers.fake_providers import (
    FakeImageProvider,
    FakeLLMProvider,
    FakeRendererProvider,
    FakeSubtitleProvider,
    FakeVoiceProvider,
)


class TestLLMProviderInterface:
    async def test_generate_script(self):
        provider = FakeLLMProvider()
        await provider.initialize()
        result = await provider.generate_script("quantum physics")
        assert isinstance(result, str)
        assert "quantum physics" in result
        await provider.shutdown()

    async def test_detect_scenes(self):
        provider = FakeLLMProvider()
        await provider.initialize()
        scenes = await provider.detect_scenes("script content")
        assert isinstance(scenes, list)
        assert len(scenes) > 0
        await provider.shutdown()

    async def test_generate_prompt(self):
        provider = FakeLLMProvider()
        await provider.initialize()
        prompt = await provider.generate_prompt({"scene": 1, "text": "intro"})
        assert isinstance(prompt, str)
        assert "scene 1" in prompt
        await provider.shutdown()

    async def test_validate(self):
        provider = FakeLLMProvider()
        assert await provider.validate() is False
        await provider.initialize()
        assert await provider.validate() is True
        await provider.shutdown()

    def test_is_llm_provider(self):
        provider = FakeLLMProvider()
        assert isinstance(provider, LLMProvider)


class TestImageProviderInterface:
    async def test_generate(self):
        provider = FakeImageProvider()
        await provider.initialize()
        result = await provider.generate("a cat")
        assert isinstance(result, str)
        assert result.endswith(".png")
        await provider.shutdown()

    async def test_validate(self):
        provider = FakeImageProvider()
        assert await provider.validate() is False
        await provider.initialize()
        assert await provider.validate() is True
        await provider.shutdown()

    def test_is_image_provider(self):
        provider = FakeImageProvider()
        assert isinstance(provider, ImageProvider)


class TestVoiceProviderInterface:
    async def test_generate(self):
        provider = FakeVoiceProvider()
        await provider.initialize()
        result = await provider.generate("hello world")
        assert isinstance(result, str)
        assert result.endswith(".wav")
        await provider.shutdown()

    async def test_validate(self):
        provider = FakeVoiceProvider()
        assert await provider.validate() is False
        await provider.initialize()
        assert await provider.validate() is True
        await provider.shutdown()

    def test_is_voice_provider(self):
        provider = FakeVoiceProvider()
        assert isinstance(provider, VoiceProvider)


class TestSubtitleProviderInterface:
    async def test_generate(self):
        provider = FakeSubtitleProvider()
        await provider.initialize()
        result = await provider.generate("/path/to/audio.wav", "hello world")
        assert isinstance(result, str)
        assert result.endswith(".srt")
        await provider.shutdown()

    async def test_validate(self):
        provider = FakeSubtitleProvider()
        assert await provider.validate() is False
        await provider.initialize()
        assert await provider.validate() is True
        await provider.shutdown()

    def test_is_subtitle_provider(self):
        provider = FakeSubtitleProvider()
        assert isinstance(provider, SubtitleProvider)


class TestRendererProviderInterface:
    async def test_render(self):
        provider = FakeRendererProvider()
        await provider.initialize()
        result = await provider.render({"scenes": []})
        assert isinstance(result, str)
        assert result.endswith(".mp4")
        await provider.shutdown()

    async def test_validate(self):
        provider = FakeRendererProvider()
        assert await provider.validate() is False
        await provider.initialize()
        assert await provider.validate() is True
        await provider.shutdown()

    def test_is_renderer_provider(self):
        provider = FakeRendererProvider()
        assert isinstance(provider, RendererProvider)


class TestInterfaceConformance:
    @pytest.mark.parametrize(
        ("provider", "interface"),
        [
            (FakeLLMProvider(), LLMProvider),
            (FakeImageProvider(), ImageProvider),
            (FakeVoiceProvider(), VoiceProvider),
            (FakeSubtitleProvider(), SubtitleProvider),
            (FakeRendererProvider(), RendererProvider),
        ],
    )
    def test_fake_providers_conform_to_interfaces(self, provider, interface):
        assert isinstance(provider, interface)

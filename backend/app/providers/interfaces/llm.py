from abc import abstractmethod
from typing import Any

from app.providers.base import Provider


class LLMProvider(Provider):
    @abstractmethod
    async def generate_script(self, topic: str, **kwargs: Any) -> str:
        """Generate a video script from a topic."""

    @abstractmethod
    async def detect_scenes(self, script: str, **kwargs: Any) -> list[dict[str, Any]]:
        """Split a script into scenes with timestamps."""

    @abstractmethod
    async def generate_prompt(self, scene: dict[str, Any], **kwargs: Any) -> str:
        """Generate an image prompt from a scene description."""

from abc import abstractmethod
from typing import Any

from app.providers.base import Provider


class RendererProvider(Provider):
    @abstractmethod
    async def render(self, timeline: dict[str, Any], **kwargs: Any) -> str:
        """Render a video from a timeline definition and return its path."""

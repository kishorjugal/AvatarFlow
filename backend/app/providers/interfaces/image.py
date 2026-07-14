from abc import abstractmethod
from typing import Any

from app.providers.base import Provider


class ImageProvider(Provider):
    @abstractmethod
    async def generate(self, prompt: str, **kwargs: Any) -> str:
        """Generate an image from a prompt and return its path."""

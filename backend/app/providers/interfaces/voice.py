from abc import abstractmethod
from typing import Any

from app.providers.base import Provider


class VoiceProvider(Provider):
    @abstractmethod
    async def generate(self, text: str, **kwargs: Any) -> str:
        """Generate voice audio from text and return its path."""

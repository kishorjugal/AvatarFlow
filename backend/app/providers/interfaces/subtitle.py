from abc import abstractmethod
from typing import Any

from app.providers.base import Provider


class SubtitleProvider(Provider):
    @abstractmethod
    async def generate(self, audio_path: str, text: str, **kwargs: Any) -> str:
        """Generate subtitles from audio and return the subtitle file path."""

from enum import StrEnum


class ProviderType(StrEnum):
    LLM = "llm"
    IMAGE = "image"
    VOICE = "voice"
    SUBTITLE = "subtitle"
    RENDERER = "renderer"


class CapabilityType(StrEnum):
    TEXT_GENERATION = "text_generation"
    IMAGE_GENERATION = "image_generation"
    VOICE_GENERATION = "voice_generation"
    SUBTITLE_GENERATION = "subtitle_generation"
    RENDERING = "rendering"


class HealthStatus(StrEnum):
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"

from app.core.exceptions import ProviderError


class ProviderNotFoundError(ProviderError):
    """Raised when a provider is not found in the registry."""


class ProviderAlreadyRegisteredError(ProviderError):
    """Raised when a provider type/name pair is already registered."""


class ProviderNotRegisteredError(ProviderError):
    """Raised when a provider is expected to be registered but is not."""


class ProviderInitializationError(ProviderError):
    """Raised when provider initialization fails."""


class ProviderHealthError(ProviderError):
    """Raised when a provider health check fails."""


class ProviderTimeoutError(ProviderError):
    """Raised when a provider operation times out."""


class ProviderConfigurationError(ProviderError):
    """Raised when provider configuration is invalid."""

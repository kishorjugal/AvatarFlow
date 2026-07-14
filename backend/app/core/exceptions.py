class AvatarFlowError(Exception):
    """Base exception for all AvatarFlow errors."""


class ConfigurationError(AvatarFlowError):
    """Raised when configuration is invalid or missing."""


class ValidationError(AvatarFlowError):
    """Raised when input validation fails."""


class ProviderError(AvatarFlowError):
    """Raised when an AI provider fails."""


class PipelineError(AvatarFlowError):
    """Raised when pipeline execution fails."""


class JobError(AvatarFlowError):
    """Raised when job operations fail."""


class AssetError(AvatarFlowError):
    """Raised when asset management fails."""


class ModelError(AvatarFlowError):
    """Raised when model management fails."""


EXCEPTION_STATUS_CODES: dict[type[AvatarFlowError], int] = {
    ConfigurationError: 500,
    ValidationError: 400,
    ProviderError: 502,
    PipelineError: 500,
    JobError: 404,
    AssetError: 500,
    ModelError: 500,
}

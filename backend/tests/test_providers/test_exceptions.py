import pytest
from app.core.exceptions import AvatarFlowError, ProviderError
from app.providers.exceptions import (
    ProviderAlreadyRegisteredError,
    ProviderConfigurationError,
    ProviderHealthError,
    ProviderInitializationError,
    ProviderNotFoundError,
    ProviderNotRegisteredError,
    ProviderTimeoutError,
)


class TestProviderExceptionHierarchy:
    @pytest.mark.parametrize(
        "exc_class",
        [
            ProviderNotFoundError,
            ProviderAlreadyRegisteredError,
            ProviderNotRegisteredError,
            ProviderInitializationError,
            ProviderHealthError,
            ProviderTimeoutError,
            ProviderConfigurationError,
        ],
    )
    def test_all_inherit_from_provider_error(self, exc_class):
        assert issubclass(exc_class, ProviderError)

    def test_provider_error_inherits_from_avatarflow_error(self):
        assert issubclass(ProviderError, AvatarFlowError)


class TestProviderExceptionMessages:
    @pytest.mark.parametrize(
        ("exc_class", "message"),
        [
            (ProviderNotFoundError, "not found"),
            (ProviderAlreadyRegisteredError, "already registered"),
            (ProviderNotRegisteredError, "not registered"),
            (ProviderInitializationError, "init failed"),
            (ProviderHealthError, "health bad"),
            (ProviderTimeoutError, "timed out"),
            (ProviderConfigurationError, "bad config"),
        ],
    )
    def test_exception_messages(self, exc_class, message):
        exc = exc_class(message)
        assert str(exc) == message

    def test_default_message_empty(self):
        exc = ProviderNotFoundError()
        assert str(exc) == ""


class TestProviderExceptionRaising:
    def test_caught_as_provider_error(self):
        with pytest.raises(ProviderError):
            raise ProviderTimeoutError("timeout")

    def test_caught_as_avatarflow_error(self):
        with pytest.raises(AvatarFlowError):
            raise ProviderConfigurationError("bad config")

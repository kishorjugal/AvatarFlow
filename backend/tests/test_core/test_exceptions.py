import pytest
from app.core.exceptions import (
    EXCEPTION_STATUS_CODES,
    AssetError,
    AvatarFlowError,
    ConfigurationError,
    JobError,
    ModelError,
    PipelineError,
    ProviderError,
    ValidationError,
)


class TestExceptionHierarchy:
    def test_all_exceptions_inherit_from_avatarflow_error(self):
        exceptions = [
            ConfigurationError,
            ValidationError,
            ProviderError,
            PipelineError,
            JobError,
            AssetError,
            ModelError,
        ]
        for exc in exceptions:
            assert issubclass(exc, AvatarFlowError)

    def test_avatarflow_error_is_base(self):
        assert issubclass(AvatarFlowError, Exception)


class TestExceptionMessage:
    def test_exception_with_message(self):
        exc = ValidationError("field is required")
        assert str(exc) == "field is required"

    def test_exception_default_message(self):
        exc = ConfigurationError()
        assert str(exc) == ""


class TestExceptionStatusCodeMapping:
    @pytest.mark.parametrize(
        ("exc_class", "expected_status"),
        [
            (ConfigurationError, 500),
            (ValidationError, 400),
            (ProviderError, 502),
            (PipelineError, 500),
            (JobError, 404),
            (AssetError, 500),
            (ModelError, 500),
        ],
    )
    def test_status_code_mapping(self, exc_class, expected_status):
        assert EXCEPTION_STATUS_CODES[exc_class] == expected_status

    def test_unknown_exception_defaults_to_500(self):
        class CustomError(AvatarFlowError):
            pass

        assert EXCEPTION_STATUS_CODES.get(CustomError, 500) == 500


class TestMROStatusCodeLookup:
    """Tests the isinstance-based lookup used by exception handlers."""

    @pytest.mark.parametrize(
        ("exc_instance", "expected_status"),
        [
            (ConfigurationError("fail"), 500),
            (ValidationError("fail"), 400),
            (ProviderError("fail"), 502),
            (PipelineError("fail"), 500),
            (JobError("fail"), 404),
            (AssetError("fail"), 500),
            (ModelError("fail"), 500),
        ],
    )
    def test_direct_exceptions_map_correctly(self, exc_instance, expected_status):
        from app.api.errors import _get_status_code

        assert _get_status_code(exc_instance) == expected_status

    def test_subclass_exception_maps_to_parent_status(self):
        class OllamaError(ProviderError):
            pass

        from app.api.errors import _get_status_code

        assert _get_status_code(OllamaError("fail")) == 502

    def test_deep_subclass_maps_to_ancestor_status(self):
        class DeepError(ProviderError):
            pass

        class VeryDeepError(DeepError):
            pass

        from app.api.errors import _get_status_code

        assert _get_status_code(VeryDeepError("fail")) == 502

    def test_unknown_exception_returns_500(self):
        class UnmappedError(AvatarFlowError):
            pass

        from app.api.errors import _get_status_code

        assert _get_status_code(UnmappedError("fail")) == 500


class TestExceptionRaising:
    def test_validation_error_caught_as_avatarflow_error(self):
        with pytest.raises(AvatarFlowError):
            raise ValidationError("bad input")

    def test_provider_error_caught_as_avatarflow_error(self):
        with pytest.raises(AvatarFlowError):
            raise ProviderError("provider unavailable")

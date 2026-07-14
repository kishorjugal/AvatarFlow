import logging

from app.core.logging import get_logger, setup_logging


class TestSetupLogging:
    def test_sets_log_level(self):
        setup_logging(level="DEBUG", env="testing")
        logger = logging.getLogger("avatarflow")
        assert logger.level == logging.DEBUG

    def test_adds_handler(self):
        setup_logging(level="INFO", env="testing")
        logger = logging.getLogger("avatarflow")
        assert len(logger.handlers) > 0

    def test_disables_propagation(self):
        setup_logging(level="INFO", env="testing")
        logger = logging.getLogger("avatarflow")
        assert logger.propagate is False

    def test_idempotent(self):
        setup_logging(level="INFO", env="testing")
        handler_count = len(logging.getLogger("avatarflow").handlers)
        setup_logging(level="INFO", env="testing")
        assert len(logging.getLogger("avatarflow").handlers) == handler_count


class TestGetLogger:
    def test_get_logger_root(self):
        logger = get_logger()
        assert logger.name == "avatarflow"

    def test_get_logger_with_name(self):
        logger = get_logger("test")
        assert logger.name == "avatarflow.test"

    def test_get_logger_returns_logger_instance(self):
        logger = get_logger("test")
        assert isinstance(logger, logging.Logger)

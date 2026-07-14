import logging
import sys


def setup_logging(level: str = "INFO", env: str = "development") -> None:
    logger = logging.getLogger("avatarflow")
    logger.setLevel(level.upper())

    if logger.handlers:
        return

    handler = logging.StreamHandler(sys.stdout)

    if env == "development":
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    else:
        formatter = logging.Formatter(
            fmt=(
                '{"timestamp": "%(asctime)s", '
                '"level": "%(levelname)s", '
                '"logger": "%(name)s", '
                '"message": "%(message)s"}'
            ),
            datefmt="%Y-%m-%dT%H:%M:%S",
        )

    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.propagate = False


def get_logger(name: str | None = None) -> logging.Logger:
    return logging.getLogger(f"avatarflow.{name}" if name else "avatarflow")

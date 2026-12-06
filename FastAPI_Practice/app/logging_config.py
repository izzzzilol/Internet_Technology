import logging
import logging.config

from app.config import settings

VALID_LOG_LEVELS = {
    "DEBUG",
    "INFO",
    "WARNING",
    "ERROR",
    "CRITICAL",
}


def setup_logging() -> None:
    log_level = settings.log_level.upper()

    if log_level not in VALID_LOG_LEVELS:
        message = (
            f"Invalid LOG_LEVEL: {log_level}. "
            f"Allowed values: {', '.join(sorted(VALID_LOG_LEVELS))}"
        )

        logging.basicConfig(level=logging.CRITICAL)
        logging.getLogger(__name__).critical(message)

        raise ValueError(message)

    logging.config.dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "standard": {
                    "format": (
                        "%(asctime)s | %(levelname)s | " "%(name)s | %(message)s"
                    ),
                },
            },
            "handlers": {
                "console": {
                    "class": "logging.StreamHandler",
                    "level": log_level,
                    "formatter": "standard",
                },
            },
            "root": {
                "level": log_level,
                "handlers": ["console"],
            },
        }
    )

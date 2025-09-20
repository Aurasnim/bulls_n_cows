import logging
import logging.config

log_config = {
    'version': 1,
    "formatters": {
        "my_formatter": {
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        },
    },
    "handlers": {
        "file_handler": {
            "class": "logging.FileHandler",
            "formatter": "my_formatter",
            "filename": "bulls_n_cows.log",
            "encoding": "utf-8",
            "mode": "w",
        },
    },
    "loggers": {
        "bulls_n_cows": {
            "handlers": ["file_handler"],
            "level": "INFO",
        },
    },
}
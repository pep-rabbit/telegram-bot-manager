import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


def load_logger() -> None:
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "[%(levelname)-8s] %(message)s", datefmt="%Y-%m-%d|%H:%M:%S"
    )
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    Path("./logs").mkdir(parents=True, exist_ok=True)

    file_handler = RotatingFileHandler(
        "logs/app.log", maxBytes=1024 * 1024 * 1024, backupCount=5
    )
    file_handler.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        "[%(asctime)s|%(levelname)-8s] <-> (%(name)s|%(lineno)d) %(message)s",
        datefmt="%Y-%m-%d|%H:%M:%S",
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

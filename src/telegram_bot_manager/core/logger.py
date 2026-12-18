import logging
import shutil
from compression import zstd
from logging.config import dictConfig
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Any

from telegram_bot_manager.core.config import Settings

DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


class CompressionRotatingFileHandler(RotatingFileHandler):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.namer = self._zstd_namer
        self.rotator = self._zstd_rotator

    @staticmethod
    def _zstd_namer(default_name: str) -> str:
        return f"{default_name}.zstd"

    @staticmethod
    def _zstd_rotator(source: str, dest: str) -> None:
        src = Path(source)
        tmp = Path(f"{dest}.tmp")

        try:
            with src.open("rb") as f_in, zstd.open(tmp, "wb", level=3) as f_out:
                shutil.copyfileobj(f_in, f_out, length=1024 * 1024)
            tmp.replace(dest)
            src.unlink(missing_ok=True)
        except Exception:
            tmp.unlink(missing_ok=True)
            raise


def build_log_config(settings: Settings) -> dict[str, Any]:
    return {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "console": {
                "format": "%(message)s",
                "datefmt": DATE_FORMAT,
            },
            "file": {
                "format": "[%(asctime)s|%(levelname)-8s] (%(name)s:%(funcName)s:%(lineno)d) %(message)s",
                "datefmt": DATE_FORMAT,
            },
        },
        "handlers": {
            "console": {
                "class": "rich.logging.RichHandler",
                "level": settings.logger.level,
                "formatter": "console",
                "rich_tracebacks": True,
                "markup": True,
            },
            "file": {
                "class": "telegram_bot_manager.core.logger.CompressionRotatingFileHandler",
                "level": "DEBUG",
                "formatter": "file",
                "filename": settings.logger.dir / settings.logger.file,
                "maxBytes": settings.logger.max_bytes,
                "backupCount": settings.logger.backup_count,
                "encoding": "utf-8",
            },
        },
        "loggers": {
            "aiogram": {"level": "WARNING"},
            "sqlalchemy": {"level": "WARNING"},
        },
        "root": {"level": "INFO", "handlers": ["console", "file"]},
    }


def load_logger(settings: Settings) -> logging.Logger:
    settings.logger.dir.mkdir(parents=True, exist_ok=True)
    dictConfig(build_log_config(settings))
    return logging.getLogger("bot")

from pathlib import Path
from typing import Annotated, Literal

from pydantic import BaseModel, BeforeValidator, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

LogLevel = Annotated[
    Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
    BeforeValidator(lambda v: v.upper() if isinstance(v, str) else v),
]


class Logger(BaseModel):
    level: LogLevel = "INFO"
    dir: Path = Path("./logs")
    file: str = "bot.log"
    max_bytes: int = Field(default=1024 * 1024 * 1024, ge=0)
    backup_count: int = Field(default=10, ge=0)


class Settings(BaseSettings):
    bot_token: SecretStr
    logger: Logger = Field(default_factory=Logger)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
    )

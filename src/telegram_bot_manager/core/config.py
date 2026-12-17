from dataclasses import dataclass
from os import getenv


class ConfigError(RuntimeError):
    """Raised when required configuration is missing or invalid."""


@dataclass(frozen=True, slots=True)
class Settings:
    bot_token: str

    @classmethod
    def from_env(cls) -> Settings:
        if not (bot_token := getenv("BOT_TOKEN")):
            raise ConfigError("BOT_TOKEN is not set")
        return cls(bot_token=bot_token)

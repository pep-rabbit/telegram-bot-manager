import asyncio
import logging

from dotenv import load_dotenv

from telegram_bot_manager.core.config import ConfigError, Settings
from telegram_bot_manager.core.factory import create_bot, create_dispatcher
from telegram_bot_manager.core.logger import load_logger

log = logging.getLogger(__name__)


async def main() -> None:
    try:
        settings = Settings.from_env()
    except ConfigError:
        log.critical("Invalid configuration", exc_info=True)
        raise

    bot = create_bot(settings)
    dispatcher = create_dispatcher()

    log.info("Starting bot...")
    try:
        await dispatcher.start_polling(bot)
    finally:
        await bot.session.close()
        log.info("Bot stopped.")


def run() -> None:
    load_dotenv()
    load_logger()

    asyncio.run(main())

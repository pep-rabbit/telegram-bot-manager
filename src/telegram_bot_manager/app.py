import asyncio
import logging

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from telegram_bot_manager.core.config import settings
from telegram_bot_manager.core.logger import load_logger
from telegram_bot_manager.database import init_db

log = logging.getLogger(__name__)


async def main() -> None:
    log.info("Starting bot...")
    log.info("Bot settings: %s", settings.model_dump())
    try:
        bot = Bot(settings.bot_token.get_secret_value())
        dispatcher = Dispatcher()

        await dispatcher.start_polling(bot)
    except Exception:
        log.critical("Error occurred while running the bot", exc_info=True)
        raise

    log.info("Bot stopped.")


def run() -> None:
    load_dotenv()
    load_logger()
    init_db()

    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log.info("Bot interrupted by user")

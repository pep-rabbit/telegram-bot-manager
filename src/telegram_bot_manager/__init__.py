import asyncio
import logging
from os import getenv

import orjson
from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from dotenv import load_dotenv

from telegram_bot_manager.core.logger import load_logger

log = logging.getLogger(__name__)


async def main() -> None:
    log.info("Starting bot...")

    if token := getenv("BOT_TOKEN"):
        bot = Bot(
            token=token,
            session=AiohttpSession(
                json_loads=orjson.loads,
                json_dumps=lambda data: orjson.dumps(data).decode(),
            ),
        )
        await Dispatcher().start_polling(bot)
    else:
        log.critical("BOT_TOKEN is not set")
        raise RuntimeError("BOT_TOKEN is not set")

    log.info("Bot stopped.")


def run() -> None:
    load_dotenv()
    load_logger()

    asyncio.run(main())

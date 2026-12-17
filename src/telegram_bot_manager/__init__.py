import asyncio
import logging
from os import getenv

import orjson
from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from dotenv import load_dotenv

from telegram_bot_manager.core.logger import load_logger

log = logging.getLogger(__name__)


def _create_bot(token: str) -> Bot:
    session = AiohttpSession(
        json_loads=orjson.loads,
        json_dumps=lambda data: orjson.dumps(data).decode(),
    )
    return Bot(token=token, session=session)


async def main() -> None:
    token = getenv("BOT_TOKEN")
    if not token:
        log.critical("BOT_TOKEN is not set")
        raise RuntimeError("BOT_TOKEN is not set")

    log.info("Starting bot...")
    bot = _create_bot(token)
    try:
        await Dispatcher().start_polling(bot)
    finally:
        await bot.session.close()
        log.info("Bot stopped.")


def run() -> None:
    load_dotenv()
    load_logger()

    asyncio.run(main())

import orjson
from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession

from telegram_bot_manager.core.config import Settings


def create_bot(settings: Settings) -> Bot:
    session = AiohttpSession(
        json_loads=orjson.loads,
        json_dumps=lambda data: orjson.dumps(data).decode(),
    )
    return Bot(token=settings.bot_token, session=session)


def create_dispatcher() -> Dispatcher:
    return Dispatcher()

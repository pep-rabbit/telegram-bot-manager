import asyncio
from os import getenv

import orjson
from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from dotenv import load_dotenv

load_dotenv()
dp = Dispatcher()

async def main() -> None:
    if token := getenv("BOT_TOKEN"):
        bot = Bot(
            token=token, 
            session=AiohttpSession(
                json_loads=orjson.loads,
                json_dumps=lambda data: orjson.dumps(data).decode()
            )
        )
        await dp.start_polling(bot)
    else:
        raise RuntimeError("BOT_TOKEN is not set")

def run() -> None:
    asyncio.run(main())
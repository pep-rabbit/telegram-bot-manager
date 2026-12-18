import asyncio
import logging

from aiogram import Bot, Dispatcher
from dishka.integrations.aiogram import setup_dishka

from telegram_bot_manager.core.config import Settings
from telegram_bot_manager.core.di import create_container


async def main() -> None:
    async with create_container() as container:
        settings = await container.get(Settings)
        log = await container.get(logging.Logger)

        log.info("Starting bot...")
        log.info("Bot settings: %s", settings.model_dump())
        try:
            bot = await container.get(Bot)
            dispatcher = await container.get(Dispatcher)

            setup_dishka(container=container, router=dispatcher, auto_inject=True)

            await dispatcher.start_polling(bot)
        except Exception:
            log.critical("Error occurred while running the bot", exc_info=True)
            raise

        log.info("Bot stopped.")


def run() -> None:
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped by user.")


if __name__ == "__main__":
    run()

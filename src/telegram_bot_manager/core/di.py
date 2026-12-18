import logging
from collections.abc import AsyncIterator, Iterator

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from dishka import AsyncContainer, Provider, Scope, make_async_container, provide
from dotenv import load_dotenv
from sqlalchemy import Engine
from sqlalchemy.orm import Session, sessionmaker

from telegram_bot_manager.core.config import Settings
from telegram_bot_manager.core.logger import load_logger
from telegram_bot_manager.database import (
    create_db_engine,
    create_session_factory,
    init_db,
)


class ConfigProvider(Provider):
    scope = Scope.APP

    @provide
    def settings(self) -> Settings:
        load_dotenv()
        return Settings()


class LoggerProvider(Provider):
    scope = Scope.APP

    @provide
    def logger(self, settings: Settings) -> logging.Logger:
        return load_logger(settings)


class DatabaseProvider(Provider):
    scope = Scope.APP

    @provide
    def engine(self) -> Iterator[Engine]:
        engine = create_db_engine()
        init_db(engine)
        yield engine
        engine.dispose()

    @provide
    def session_factory(self, engine: Engine) -> sessionmaker[Session]:
        return create_session_factory(engine)

    @provide(scope=Scope.REQUEST)
    def session(self, factory: sessionmaker[Session]) -> Iterator[Session]:
        with factory() as session:
            yield session


class BotProvider(Provider):
    scope = Scope.APP

    @provide
    async def bot(self, settings: Settings) -> AsyncIterator[Bot]:
        bot = Bot(token=settings.bot_token.get_secret_value())
        try:
            yield bot
        finally:
            await bot.session.close()

    @provide
    def dispatcher(self) -> Dispatcher:
        return Dispatcher(storage=MemoryStorage())


def create_container() -> AsyncContainer:
    return make_async_container(
        ConfigProvider(),
        LoggerProvider(),
        DatabaseProvider(),
        BotProvider(),
    )

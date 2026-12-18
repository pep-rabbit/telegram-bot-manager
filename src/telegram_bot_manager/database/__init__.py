from sqlalchemy import Engine

from .model import Model
from .session import create_db_engine, create_session_factory


def init_db(engine: Engine) -> None:
    Model.metadata.create_all(engine)


__all__ = ["Model", "create_db_engine", "create_session_factory", "init_db"]

from .model import Model
from .session import Session, engine


def init_db() -> None:
    Model.metadata.drop_all(engine)
    Model.metadata.create_all(engine)


__all__ = ["Model", "Session", "engine", "init_db"]

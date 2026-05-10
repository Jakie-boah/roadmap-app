from dishka import make_async_container

from src.infrastructure.config.config_storage import Config
from src.infrastructure.ioc_container import LoggerProvider, PostgresProvider, UseCaseProvider


def create_container(config: Config):
    return make_async_container(
        LoggerProvider(),
        PostgresProvider(),
        UseCaseProvider(),
        context={Config: config}
    )

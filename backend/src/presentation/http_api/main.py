from dishka import make_async_container, AsyncContainer
from fastapi import FastAPI
from dishka.integrations.fastapi import setup_dishka
from src.infrastructure.config.config_loader import load_config_from_env
from src.infrastructure.config.config_storage import Config
from src.infrastructure.ioc_container import LoggerProvider, PostgresProvider, UseCaseProvider
from src.presentation.http_api.router import router
from src.presentation.http_api.middleware import ErrorHandlerMiddleware


def create_container(config: Config) -> AsyncContainer:
    return make_async_container(
        LoggerProvider(),
        PostgresProvider(),
        UseCaseProvider(),
        context={Config: config}
    )


def create_app() -> FastAPI:
    app = FastAPI(
        title="Roadmap",
        root_path="/api",
    )

    @app.get("/health")
    async def healthcheck():
        return {"status": "ok"}

    app.include_router(router)
    app.add_middleware(ErrorHandlerMiddleware)
    return app


def app_factory() -> FastAPI:
    config: Config = load_config_from_env()
    app = create_app()
    container = create_container(config)

    setup_dishka(container=container, app=app)
    return app

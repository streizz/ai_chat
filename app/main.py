from fastapi import FastAPI

from app.api.v1.health import router as health_router
from app.api.v1.chat import router as chat_router
from app.config.settings import settings


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.service_name,
        version="0.1.0",
    )

    app.include_router(health_router, prefix="/v1", tags=["health"])
    app.include_router(chat_router, prefix="/v1", tags=["chat"])

    return app


app = create_app()


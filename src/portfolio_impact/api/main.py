"""FastAPI application factory.

Routes are versioned under /api/v1. Phase 1 exposes health only; portfolio
routes are added as the Phase 1 work progresses.
"""

from __future__ import annotations

from fastapi import APIRouter, FastAPI
from pydantic import BaseModel

from portfolio_impact import __version__
from portfolio_impact.config import get_settings


class HealthResponse(BaseModel):
    status: str
    version: str
    environment: str


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title="Portfolio Impact Intelligence Agent",
        version=__version__,
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
    )

    v1 = APIRouter(prefix="/api/v1")

    @v1.get("/health", response_model=HealthResponse, tags=["system"])
    def health() -> HealthResponse:
        return HealthResponse(
            status="ok",
            version=__version__,
            environment=settings.app_env,
        )

    app.include_router(v1)
    return app


app = create_app()

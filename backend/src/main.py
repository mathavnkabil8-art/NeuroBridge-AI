"""
NeuroBridge AI — FastAPI Application & Cloudflare Python Workers ASGI Entrypoint
Runs natively on Cloudflare Python Workers via `workers.asgi` and also supports
local CPython testing via FastAPI TestClient / Uvicorn.
"""

import os
from typing import List

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from api.routes import router as api_router
from core.catalog import APP_TITLE, APP_VERSION


def _parse_allowed_origins(raw: str | None = None) -> List[str]:
    configured = raw if raw is not None else os.environ.get(
        "ALLOWED_ORIGINS",
        "http://localhost:3000,http://127.0.0.1:3000",
    )
    origins = [origin.strip() for origin in configured.split(",") if origin.strip()]
    return origins or ["http://localhost:3000"]


def create_app() -> FastAPI:
    application = FastAPI(
        title=f"{APP_TITLE} API",
        description=(
            "Stateless computational neuroscience REST API powering the NeuroBridge AI "
            "Virtual Neuroscience Laboratory. Designed for Cloudflare Python Workers."
        ),
        version=APP_VERSION,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=_parse_allowed_origins(),
        allow_credentials=False,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["Content-Type", "Accept"],
    )

    application.include_router(api_router)

    @application.exception_handler(Exception)
    async def safe_unhandled_exception_handler(_request: Request, _exc: Exception) -> JSONResponse:
        # Never leak stack traces, internal paths, or secrets in public API responses
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal simulation service error. Please verify input parameters and try again."},
        )

    @application.get("/", tags=["Root"])
    async def root() -> dict:
        return {
            "service": f"{APP_TITLE} API",
            "version": APP_VERSION,
            "health": "/api/health",
            "docs": "/docs",
        }

    return application


app = create_app()

def _sync_worker_env(env) -> None:
    """Propagate Cloudflare Worker env vars into process env before handling ASGI requests."""
    if env is None:
        return
    allowed = getattr(env, "ALLOWED_ORIGINS", None)
    if allowed:
        os.environ["ALLOWED_ORIGINS"] = str(allowed)


# Cloudflare Python Workers official ASGI entrypoint.
# Guarded so local CPython tooling (pytest, uvicorn) works without the Workers SDK.
try:
    from workers import WorkerEntrypoint, asgi  # type: ignore[import-not-found]

    class Default(WorkerEntrypoint):
        async def fetch(self, request):
            _sync_worker_env(self.env)
            return await asgi.fetch(create_app(), request, self.env)
except ImportError:
    Default = None

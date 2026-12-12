"""FastAPI application entrypoint for Writers' Orchard."""

from fastapi import FastAPI

from backend.config import get_settings


def create_app() -> FastAPI:
    """Construct and configure the FastAPI application."""
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        description="Phase 0 NLP Course MVP backend for Writers' Orchard.",
    )

    @app.get("/health", tags=["system"])
    def health_check() -> dict[str, str]:
        """Verify that the backend service is running."""
        return {
            "status": "ok",
            "app": settings.app_name,
            "environment": settings.app_env,
        }

    # Feature routers (topics, library, essays) will be registered here in Layer 1/2.
    return app


app = create_app()

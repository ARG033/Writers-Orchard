"""Baseline health and configuration smoke tests for Phase 0."""

import json

from fastapi.testclient import TestClient

from backend.config import get_settings
from backend.main import app


def test_health_endpoint_returns_ok() -> None:
    """GET /health should return HTTP 200 and basic service status."""
    client = TestClient(app)
    response = client.get("/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["app"] == "Writers' Orchard"
    assert "environment" in payload


def test_categories_seed_file_is_valid_json() -> None:
    """Seed categories config should exist and include the 'other' fallback category."""
    settings = get_settings()
    assert settings.categories_path.exists()

    data = json.loads(settings.categories_path.read_text(encoding="utf-8"))
    categories = data.get("categories", [])
    assert len(categories) >= 2
    assert any(cat.get("id") == "other" for cat in categories)

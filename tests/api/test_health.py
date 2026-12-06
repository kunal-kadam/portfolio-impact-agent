import pytest
from fastapi.testclient import TestClient

from portfolio_impact.api.main import create_app


@pytest.mark.api
def test_health_returns_ok() -> None:
    client = TestClient(create_app())
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["environment"] == "test"
    assert body["version"] == "0.1.0"


@pytest.mark.api
def test_openapi_schema_is_generated() -> None:
    client = TestClient(create_app())
    response = client.get("/api/openapi.json")
    assert response.status_code == 200
    assert "/api/v1/health" in response.json()["paths"]

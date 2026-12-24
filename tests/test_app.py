import app as application


def test_health_endpoint():
    client = application.app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_facility_data():
    client = application.app.test_client()

    response = client.get("/api/facilities")

    assert response.status_code == 200

    data = response.json

    assert data["total_facilities"] == 3
    assert len(data["facilities"]) == 3


def test_total_generation():
    total = sum(
        facility["generation"]
        for facility in application.FACILITIES
    )

    assert total == 690


def test_controlled_failure(monkeypatch):
    monkeypatch.setenv("SIMULATE_FAILURE", "true")

    client = application.app.test_client()

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json["status"] == "unhealthy"


def test_request_id():
    client = application.app.test_client()

    response = client.get(
        "/health",
        headers={"X-Request-ID": "test-request-123"}
    )

    assert response.headers["X-Request-ID"] == "test-request-123"

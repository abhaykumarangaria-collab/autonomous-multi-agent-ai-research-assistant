import pytest

from research_assistant.app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "running"


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "healthy"


def test_research_requires_topic(client):
    response = client.post("/api/research", json={})

    assert response.status_code == 400


def test_research_rejects_long_topic(client):
    response = client.post("/api/research", json={"topic": "A" * 501})

    assert response.status_code == 400

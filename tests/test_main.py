
import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        app.state.notes.clear()
        yield test_client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to QuickNotes API"


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_note(client):
    response = client.post(
        "/notes",
        json={
            "title": "Learn CI/CD",
            "content": "Build my first pipeline"
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learn CI/CD"


def test_get_notes(client):
    client.post(
        "/notes",
        json={
            "title": "Docker",
            "content": "Learn Docker images"
        }
    )

    response = client.get("/notes")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_invalid_note(client):
    response = client.post(
        "/notes",
        json={
            "title": "",
            "content": "Some content"
        }
    )

    assert response.status_code == 422


def test_note_not_found(client):
    response = client.get("/notes/999")

    assert response.status_code == 404

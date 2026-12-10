import pytest
import database

from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "test.db"
    )

    with TestClient(app) as test_client:
        yield test_client

def test_home(client):
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Welcome to TaskFlow API"
    }

def test_create_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Learn Automated Testing",
            "description": "Study pytest",
            "completed": False
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Learn Automated Testing"
    assert data["completed"] is False
    assert "id" in data
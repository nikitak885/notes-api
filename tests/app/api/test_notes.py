# test_health.py
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.main import app          
from app.core.database import get_db   
from datetime import datetime, timezone

from app.services import NoteService


@pytest.fixture
def mock_db():
    return MagicMock()


@pytest.fixture
def client(mock_db):
    app.dependency_overrides[get_db] = lambda: mock_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_health_returns_ok(client, mock_db):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_executes_select_1(client, mock_db):
    client.get("/ready")

    mock_db.execute.assert_called_once()
    executed_stmt = mock_db.execute.call_args[0][0]
    assert str(executed_stmt) == "SELECT 1"


def test_health_db_failure_raises(mock_db):
    """If the DB is down, the endpoint should not report ok."""
    mock_db.execute.side_effect = OperationalError("SELECT 1", {}, Exception("db down"))
    app.dependency_overrides[get_db] = lambda: mock_db

    # raise_server_exceptions=False so we get a 500 response instead of the exception
    with TestClient(app, raise_server_exceptions=False) as c:
        response = c.get("/ready")

    app.dependency_overrides.clear()
    assert response.status_code == 500

#test case for create_note endpoint

def test_create_note_success(client, mock_db):
    mock_db.refresh.side_effect = lambda note: (
        setattr(note, "id", 1),
        setattr(note, "created_at", datetime.now(timezone.utc))
    )
    response = client.post("/api/v1/createnotes", json={"title": "Test Note", "content": "Test Content"})

    assert response.status_code == 201
    data = response.json()

    assert data["id"] == 1
    assert data["title"] == "Test Note"
    assert data["content"] == "Test Content"
    assert data["created_at"] is not None 

    mock_db.add.assert_called_once()
    mock_db.commit.assert_called_once()
    mock_db.refresh.assert_called_once()

def test_create_note_invalid_payload(client):
    response = client.post("/api/v1/createnotes", json={"title": "", "content": "Test Content"})
    assert response.status_code == 422
    data = response.json()
    error = data["detail"][0]
    assert error["loc"] == ["body", "title"]
    assert error["msg"] == "String should have at least 1 character"

def test_create_note_empty_content(client, mock_db):
    mock_db.refresh.side_effect = lambda note: (
        setattr(note, "id", 2),
        setattr(note, "created_at", datetime.now(timezone.utc))
    )
    response = client.post("/api/v1/createnotes", json={"title": "Note with no content"})

    assert response.status_code == 201
    data = response.json()

    assert data["id"] == 2
    assert data["title"] == "Note with no content"
    assert data["content"] is None
    assert data["created_at"] is not None

    mock_db.add.assert_called_once()
    mock_db.commit.assert_called_once()
    mock_db.refresh.assert_called_once()

def test_create_note_missing_title(client):
    response = client.post("/api/v1/createnotes", json={"content": "Content without title"})
    assert response.status_code == 422
    data = response.json()
    error = data["detail"][0]
    assert error["loc"] == ["body", "title"]
    assert error["msg"] == "Field required"

def test_create_note_missing_content(client, mock_db):
    mock_db.refresh.side_effect = lambda note: (
        setattr(note, "id", 3),
        setattr(note, "created_at", datetime.now(timezone.utc))
    )
    response = client.post("/api/v1/createnotes", json={"title": "Title without content"})

    assert response.status_code == 201
    data = response.json()

    assert data["id"] == 3
    assert data["title"] == "Title without content"
    assert data["content"] is None
    assert data["created_at"] is not None

    mock_db.add.assert_called_once()
    mock_db.commit.assert_called_once()
    mock_db.refresh.assert_called_once()

def test_get_note(client : TestClient, mock_db :MagicMock ):
    excepted_notes = [
        {"id": 1, "title": "First Note", "content": "Hello world","created_at": "2026-12-20T10:00:00Z"},
        {"id": 2, "title": "Second Note", "content": "FastAPI testing", "created_at": "2026-12-20T10:00:00Z"},
    ]
    mock_db.query.return_value.all.return_value = excepted_notes
    response = client.get("/api/v1/readnotes")
    #response = client.get("/api/v1/readnotes")
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json() == excepted_notes

def test_get_note_not_found(client: TestClient, mock_db :MagicMock ):
    mock_db.refresh.side_effect = lambda note: setattr(note, "id", 2)
    response = client.get("/api/v1/readnotes/1")
    assert response.status_code == 404

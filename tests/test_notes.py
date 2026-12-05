# test_health.py
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.main import app          # adjust to your module path
from app.database import get_db   # adjust to where get_db lives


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
    client.get("/health")

    mock_db.execute.assert_called_once()
    executed_stmt = mock_db.execute.call_args[0][0]
    assert str(executed_stmt) == "SELECT 1"


def test_health_db_failure_raises(mock_db):
    """If the DB is down, the endpoint should not report ok."""
    mock_db.execute.side_effect = OperationalError("SELECT 1", {}, Exception("db down"))
    app.dependency_overrides[get_db] = lambda: mock_db

    # raise_server_exceptions=False so we get a 500 response instead of the exception
    with TestClient(app, raise_server_exceptions=False) as c:
        response = c.get("/health")

    app.dependency_overrides.clear()
    assert response.status_code == 500
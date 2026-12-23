from app.core.database import Base, get_db, engine, SessionLocal

from unittest.mock import MagicMock


class TestDatabase:
    def test_engine_create(self):
        assert engine is not None

    def test_session_local_created(self):
        db = SessionLocal()
        assert db is not None
        db.close()

    def test_base_class(self):
        assert Base is not None
        assert hasattr(Base, "metadata")

    def test_get_db_yields_session(self, monkeypatch):
        mock_db = MagicMock()

        monkeypatch.setattr(
            "app.core.database.SessionLocal",
            lambda: mock_db
            )
        db_generator = get_db()
        db = next(db_generator)

        assert db is mock_db
        db_generator.close()
        mock_db.close.assert_called_once()


from app.core.config import Settings


class TestConfig:
    def test_default_database_url(self, monkeypatch):
        monkeypatch.delenv("DATABASE_URL", raising=False)
        config = Settings()

        assert config.database_url == "postgresql://notes:notes@localhost:5434/notes"

    def test_database_url_environment_override(self, monkeypatch):
        monkeypatch.setenv("DATABASE_URL", "sqlite:///./test.db")

        config = Settings()

        assert config.database_url == "sqlite:///./test.db"

    def test_database_url_is_a_string(self):
        config = Settings()

        assert isinstance(config.database_url, str)


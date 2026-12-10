from app.db import normalize_database_url


def test_normalize_neon_pooled_postgres_url():
    url = "postgresql://user:password@ep-example-pooler.region.aws.neon.tech/neondb?sslmode=require"
    assert normalize_database_url(url) == (
        "postgresql+psycopg://user:password@ep-example-pooler.region.aws.neon.tech/neondb?sslmode=require"
    )


def test_normalize_legacy_postgres_scheme():
    assert normalize_database_url("postgres://user:password@host/db") == (
        "postgresql+psycopg://user:password@host/db"
    )


def test_leave_sqlite_url_unchanged():
    assert normalize_database_url("sqlite:///./data/jarvis.db") == "sqlite:///./data/jarvis.db"

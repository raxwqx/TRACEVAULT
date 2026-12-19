import pytest

import tracevault.core as core
import tracevault.db as db


@pytest.fixture
def vault(tmp_path, monkeypatch):
    """Isolate the database and evidence root inside a temporary directory."""
    monkeypatch.setattr(db, "DB_PATH", tmp_path / "data" / "tracevault.db")
    monkeypatch.setattr(core, "APP_DIR", tmp_path)
    db.init_db()
    return tmp_path

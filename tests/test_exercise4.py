import os
from unittest.mock import MagicMock
import exercise4


def test_admin_password_from_env(monkeypatch):
    monkeypatch.setenv("ADMIN_PASSWORD", "secret_env_pass")
    assert os.environ.get("ADMIN_PASSWORD") == "secret_env_pass"
    assert exercise4.check_admin("secret_env_pass") is True
    assert exercise4.check_admin("wrong") is False


def test_find_user_parameterized():
    db = MagicMock()
    db.execute.return_value.fetchone.return_value = ("u1", "alice")
    row = exercise4.find_user(db, "alice")
    assert row == ("u1", "alice")
    sql, params = db.execute.call_args[0]
    assert "username" in sql.lower()
    assert "alice" not in sql
    assert "alice" in params

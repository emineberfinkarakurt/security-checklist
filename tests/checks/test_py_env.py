from src.seccheck.checks.py_env import check_venv_active

def test_check_venv_active_runs():
    res = check_venv_active()
    assert res.code == "Py002"
    assert isinstance(res.passed, bool)

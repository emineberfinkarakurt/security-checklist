from src.seccheck.checks.windows import (
    check_windows_update_service,
    check_windows_defender_status,
)

def test_win_update_simulated():
    r = check_windows_update_service(probe=False)
    assert r.id == "UPD001"
    assert "Windows" in r.title
    assert r.status in {"PASS", "WARN", "UNKNOWN"}
    assert isinstance(r.message, str)

def test_win_defender_simulated():
    r = check_windows_defender_status(probe=False)
    assert r.id == "DEF001"
    assert "Windows" in r.title
    assert r.status in {"PASS", "WARN", "UNKNOWN"}

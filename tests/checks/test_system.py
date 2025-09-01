from src.seccheck.checks.system import check_disk_free

def test_disk_free_has_data():
    res = check_disk_free()
    assert res.code == "Sys001"
    assert "pct_free" in (res.data or {})

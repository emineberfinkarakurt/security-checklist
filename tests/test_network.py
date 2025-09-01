from src.seccheck.checks.network import check_open_ports

def test_check_open_ports_empty_is_pass():
    r = check_open_ports(ports=())
    assert r.id == "NET001"
    assert "Port" in r.title
    assert r.status == "PASS"
    assert isinstance(r.message, str)

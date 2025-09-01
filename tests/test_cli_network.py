from pathlib import Path
import json

from src.seccheck.cli import run_quick_scan

def test_quick_scan_includes_net_when_requested(tmp_path: Path):
    out = tmp_path / "scan.json"
    p = run_quick_scan(
        output=str(out),
        include_network=True,
        network_ports=(),  # boş => NET001 PASS ve deterministik
    )
    data = json.loads(out.read_text(encoding="utf-8"))
    ids = {item.get("id") for item in data}
    assert "NET001" in ids

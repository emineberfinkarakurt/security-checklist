from pathlib import Path
import json
from src.seccheck.cli import run_quick_scan

def test_quick_scan_includes_windows_when_requested(tmp_path: Path):
    out = tmp_path / "scan.json"
    run_quick_scan(
        output=str(out),
        include_network=False,   # testte sade tutalım
        include_windows=True,
        windows_probe=False,     # deterministik sonuç
    )
    data = json.loads(out.read_text(encoding="utf-8"))
    ids = {item.get("id") for item in data}
    assert {"UPD001", "DEF001"} <= ids

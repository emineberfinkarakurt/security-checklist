from src.seccheck.cli import run_quick_scan
from src.seccheck.reporters.markdown import to_markdown
import json, os

os.makedirs("reports", exist_ok=True)
res = run_quick_scan(
    include_network=True,
    include_windows=True,
    windows_probe=False,     # deterministik: PASS/WARN üretir
    network_ports=(),        # boş liste -> NET001 PASS
)

open("reports/day6-quickscan.md","w",encoding="utf-8").write(to_markdown(res))
open("reports/day6-quickscan.json","w",encoding="utf-8").write(
    json.dumps([r.__dict__ for r in res], indent=2, ensure_ascii=False)
)
print("Quick scan raporları üretildi.")

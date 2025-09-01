from typing import List
from ..core import CheckResult

def to_markdown(results: List[CheckResult]) -> str:
    total = len(results)
    failed = sum(1 for r in results if not r.passed)
    ok = total - failed
    lines = []
    lines.append(f"# Security Checklist Raporu")
    lines.append("")
    lines.append(f"- Toplam denetim: **{total}**")
    lines.append(f"- Başarılı: **{ok}**, Başarısız: **{failed}**")
    lines.append("")
    lines.append("| Kod | Başlık | Durum | Önem | Mesaj |")
    lines.append("|---|---|---|---|---|")
    for r in results:
        durum = "✅ Geçti" if r.passed else "❌ Kaldı"
        lines.append(f"| {r.code} | {r.title} | {durum} | {r.severity} | {r.message} |")
    return "\n".join(lines)

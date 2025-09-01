import shutil
from ..core import register, CheckResult

@register("Sys001")
def check_disk_free() -> CheckResult:
    total, used, free = shutil.disk_usage(".")
    pct_free = (free / total) * 100.0 if total else 0.0
    threshold = 10.0  # %10 altı uyarı
    passed = pct_free >= threshold
    return CheckResult(
        code="Sys001",
        title="Disk boş alan eşiği",
        passed=passed,
        severity="medium" if not passed else "low",
        message=f"Boş alan %{pct_free:.1f} (eşik %{threshold}).",
        data={"total": total, "used": used, "free": free, "pct_free": pct_free}
    )

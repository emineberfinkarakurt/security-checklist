import os, sys, json, subprocess
from ..core import register, CheckResult

@register("Py002")
def check_venv_active() -> CheckResult:
    in_venv = (
        hasattr(sys, "real_prefix")
        or (hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix)
        or os.environ.get("VIRTUAL_ENV") is not None
    )
    return CheckResult(
        code="Py002",
        title="Virtualenv aktifliği",
        passed=in_venv,
        severity="medium",
        message="Sanal ortam aktif." if in_venv else "Sanal ortam aktif değil.",
        data={"VIRTUAL_ENV": os.environ.get("VIRTUAL_ENV")}
    )

def _pip_audit_run() -> list:
    # pip-audit kurulu değilse veya internet yoksa hata dönebilir — CLI default'ta bunu dışlar.
    proc = subprocess.run(
        [sys.executable, "-m", "pip_audit", "-f", "json"],
        capture_output=True, text=True
    )
    # 0: zafiyet yok, 1: zafiyet var  ikisi de geçerli çıktıdır.
    if proc.returncode not in (0, 1):
        raise RuntimeError(proc.stderr.strip() or "pip-audit çalışmadı")
    return json.loads(proc.stdout or "[]")

@register("Py003")
def check_pip_audit() -> CheckResult:
    try:
        vulns = _pip_audit_run()
        found = len(vulns)
        passed = (found == 0)
        return CheckResult(
            code="Py003",
            title="pip-audit zafiyet taraması",
            passed=passed,
            severity="high" if not passed else "low",
            message=(f"{found} paket zafiyeti bulundu." if not passed else "Zafiyet bulunamadı."),
            data={"vulnerabilities": vulns}
        )
    except Exception as e:
        return CheckResult(
            code="Py003",
            title="pip-audit zafiyet taraması",
            passed=False,
            severity="medium",
            message=f"pip-audit çalıştırılamadı: {e}",
            data=None
        )

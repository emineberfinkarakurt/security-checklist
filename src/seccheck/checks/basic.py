# src/seccheck/checks/basic.py
import platform
import sys
from . import CheckResult


def check_os() -> CheckResult:
    """
    İşletim sistemi bilgisini döndürür.
    Test beklentisi:
      - id == "OS001"
      - title içinde "İşletim Sistemi" geçmeli
    """
    os_name = platform.system() or "Unknown"

    if os_name == "Windows":
        return CheckResult(
            id="OS001",
            title="İşletim Sistemi Windows",
            status="PASS",
            message=f"Tespit edilen OS: {os_name}",
        )

    # Windows dışındaki sistemlerde uyarı ver
    return CheckResult(
        id="OS001",
        title=f"İşletim Sistemi {os_name}",
        status="WARN",
        message=f"Bu araç Windows odaklıdır. Tespit edilen OS: {os_name}",
        remediation="Windows üzerinde çalıştırın veya kuralları kendi OSunuza uyarlayın.",
    )


def check_python_version(min_major: int = 3, min_minor: int = 10) -> CheckResult:
    """
    Python sürümünü kontrol eder.
    Test beklentisi:
      - id == "Py001"
      - title içinde "Python" geçmeli
    """
    v = sys.version_info
    cur_major_minor = f"{v.major}.{v.minor}"
    cur_full = f"{v.major}.{v.minor}.{v.micro}"
    required = f"{min_major}.{min_minor}"

    if (v.major, v.minor) >= (min_major, min_minor):
        return CheckResult(
            id="Py001",
            title=f"Python Sürümü {cur_major_minor}",
            status="PASS",
            message=f"Mevcut sürüm: {cur_full} (gereken  {required})",
        )

    return CheckResult(
        id="Py001",
        title=f"Python Sürümü {cur_major_minor}",
        status="WARN",
        message=f"Gerekli sürüm  {required}, mevcut: {cur_full}",
        remediation=f"Lütfen Python {required}+ sürümüne güncelleyin.",
    )

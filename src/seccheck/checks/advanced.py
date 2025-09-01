# src/seccheck/checks/advanced.py

import shutil
from . import CheckResult

def check_disk_space(min_gb: int = 5) -> CheckResult:
    """
    C: sürücüsünde en az min_gb kadar boş alan var mı kontrol eder.
    """
    try:
        total, used, free = shutil.disk_usage("C:\\")
        free_gb = free // (2**30)

        if free_gb >= min_gb:
            return CheckResult(
                id="DSK001",
                title="Disk Boş Alan Kontrolü",
                status="PASS",
                message=f"Boş alan: {free_gb} GB",
            )
        else:
            return CheckResult(
                id="DSK001",
                title="Disk Boş Alan Kontrolü",
                status="FAIL",
                message=f"Boş alan yetersiz: {free_gb} GB",
                remediation=f"En az {min_gb} GB boş alan bırakılmalı.",
            )
    except Exception as e:
        return CheckResult(
            id="DSK001",
            title="Disk Boş Alan Kontrolü",
            status="UNKNOWN",
            message=f"Hata: {e}",
        )

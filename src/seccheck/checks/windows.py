# src/seccheck/checks/windows.py
import platform
import subprocess
import json
import shutil
from . import CheckResult


def _is_windows() -> bool:
    return platform.system() == "Windows"


def check_windows_update_service(probe: bool = True) -> CheckResult:
    """
    Windows Update (wuauserv) servis durumunu kontrol eder.
    - probe=False iken simüle PASS döner (testler için deterministik).
    """
    title = "Windows Update Servisi"
    if not _is_windows():
        return CheckResult(
            id="UPD001",
            title=title,
            status="WARN",
            message="Windows dışı sistem.",
            remediation="Windows üzerinde çalıştırın.",
        )
    if not probe:
        return CheckResult(
            id="UPD001",
            title=title,
            status="PASS",
            message="(simülasyon) wuauserv RUNNING.",
        )
    try:
        completed = subprocess.run(
            ["sc", "query", "wuauserv"],
            capture_output=True, text=True, timeout=6
        )
        output = (completed.stdout or "") + (completed.stderr or "")
        running = "RUNNING" in output.upper()
        status = "PASS" if running else "WARN"
        msg = "wuauserv RUNNING" if running else "wuauserv RUNNING değil"
        rem = None if running else "Yönetici PowerShell: sc start wuauserv"
        return CheckResult(id="UPD001", title=title, status=status, message=msg, remediation=rem)
    except Exception as e:
        return CheckResult(id="UPD001", title=title, status="UNKNOWN", message=f"Hata: {type(e).__name__}")


def check_windows_defender_status(probe: bool = True) -> CheckResult:
    """
    Windows Defender gerçek zamanlı koruma durumunu kontrol eder.
    - probe=False iken simüle PASS döner (testler için deterministik).
    """
    title = "Windows Defender Durumu"
    if not _is_windows():
        return CheckResult(
            id="DEF001",
            title=title,
            status="WARN",
            message="Windows dışı sistem.",
            remediation="Windows üzerinde çalıştırın.",
        )
    if not probe:
        return CheckResult(
            id="DEF001",
            title=title,
            status="PASS",
            message="(simülasyon) Gerçek zamanlı koruma açık.",
        )
    try:
        # Öncelik: PowerShell Get-MpComputerStatus
        ps = shutil.which("powershell") or shutil.which("pwsh")
        if ps:
            cmd = [ps, "-NoProfile", "-Command", "Get-MpComputerStatus | ConvertTo-Json -Compress"]
            completed = subprocess.run(cmd, capture_output=True, text=True, timeout=8)
            if completed.returncode == 0 and (completed.stdout or "").strip():
                data = json.loads(completed.stdout)
                rtp = bool(data.get("RealTimeProtectionEnabled", False))
                status = "PASS" if rtp else "WARN"
                msg = "Gerçek zamanlı koruma açık" if rtp else "Gerçek zamanlı koruma kapalı"
                rem = None if rtp else "Windows Güvenliği > Virüs ve tehdit koruması > Gerçek zamanlı korumayı açın."
                return CheckResult(id="DEF001", title=title, status=status, message=msg, remediation=rem)

        # Yedek: WinDefend servis durumu
        completed = subprocess.run(
            ["sc", "query", "WinDefend"],
            capture_output=True, text=True, timeout=6
        )
        output = (completed.stdout or "") + (completed.stderr or "")
        running = "RUNNING" in output.upper()
        status = "PASS" if running else "WARN"
        msg = "WinDefend RUNNING" if running else "WinDefend RUNNING değil"
        rem = None if running else "Windows Defender hizmetini etkinleştirin."
        return CheckResult(id="DEF001", title=title, status=status, message=msg, remediation=rem)
    except Exception as e:
        return CheckResult(id="DEF001", title=title, status="UNKNOWN", message=f"Hata: {type(e).__name__}")

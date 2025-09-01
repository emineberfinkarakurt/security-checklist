import os, platform
from ..core import register, CheckResult

@register("OS002")
def check_admin_root() -> CheckResult:
    is_admin = False
    try:
        if os.name == "nt":
            import ctypes
            is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
        else:
            is_admin = (os.geteuid() == 0)
    except Exception:
        is_admin = False

    # Güvenlik açısından root/admin olmamak tercih edilir.
    return CheckResult(
        code="OS002",
        title="Admin/Root yetkisi",
        passed=not is_admin,
        severity="medium" if is_admin else "low",
        message="Süreç admin/root yetkisinde." if is_admin else "Süreç normal kullanıcı yetkisinde.",
        data={"is_admin": is_admin, "platform": platform.platform()}
    )

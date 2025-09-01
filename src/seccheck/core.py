from typing import Callable, Dict, List, Optional

class CheckResult:
    """
    Geriye dönük uyumlu sonuç nesnesi.
    - Eski format: id, title, status("PASS"/"FAIL"/"WARN"/"UNKNOWN"), message, remediation?
    - Yeni format: code, title, passed(bool), severity("low/medium/high"), message, data?
    """
    def __init__(
        self,
        id: Optional[str] = None,
        code: Optional[str] = None,
        title: str = "",
        status: Optional[str] = None,
        passed: Optional[bool] = None,
        severity: Optional[str] = None,
        message: str = "",
        remediation: Optional[str] = None,
        data: Optional[dict] = None,
    ):
        code = code or id
        if code is None:
            raise ValueError("CheckResult requires 'code' or 'id'.")

        self.code = str(code)
        self.id = self.code  # eski testler result.id bekliyor
        self.title = title
        self.message = message
        self.remediation = remediation
        self.data = data

        # 1) status'u normalize et ve sakla
        if status is not None:
            norm_status = str(status).upper()
        else:
            # status yoksa, passed bilgisinden üret (yoksa UNKNOWN)
            if passed is True:
                norm_status = "PASS"
            elif passed is False:
                norm_status = "FAIL"
            else:
                norm_status = "UNKNOWN"
        self.status = norm_status  # <<< ESKİ TESTLER BUNU OKUYOR

        # 2) passed'ı status'tan türet (gerekiyorsa)
        if passed is None:
            if norm_status in ("PASS", "OK", "SUCCESS", "PASSED"):
                passed = True
            elif norm_status in ("FAIL", "FAILED", "ERROR"):
                passed = False
            elif norm_status in ("WARN", "WARNING", "UNKNOWN"):
                passed = False
            else:
                passed = False
        self.passed = bool(passed)

        # 3) severity varsayılanı
        if severity is None:
            if self.passed:
                severity = "low"
            elif norm_status in ("WARN", "WARNING", "UNKNOWN"):
                severity = "medium"
            else:
                severity = "high"
        self.severity = severity

# Basit registry
_REGISTRY: Dict[str, Callable[[], "CheckResult"]] = {}

def register(code: str):
    def deco(fn: Callable[[], "CheckResult"]):
        _REGISTRY[code] = fn
        return fn
    return deco

def run_checks(select: Optional[List[str]] = None,
               exclude: Optional[List[str]] = None) -> List["CheckResult"]:
    checks = list(_REGISTRY.items())
    if select:
        sel = set(select)
        checks = [(k, v) for k, v in checks if k in sel]
    if exclude:
        exc = set(exclude)
        checks = [(k, v) for k, v in checks if k not in exc]
    results: List["CheckResult"] = []
    for code, fn in checks:
        try:
            results.append(fn())
        except Exception as e:
            results.append(CheckResult(
                code=code, title=f"{code} failed",
                passed=False, severity="high",
                message=f"Check crashed: {e!r}", data=None
            ))
    return results

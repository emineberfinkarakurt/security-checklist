# Geriye dönük uyumluluk: Eski modüller "from . import CheckResult" diyordu.
from ..core import CheckResult, register  # re-export

# Denetim modüllerini import ederek register() çağrılarının çalışmasını sağlarız.
def _safe_import(name):
    try:
        __import__(name, fromlist=["*"])
    except Exception:
        pass

_pkg = __name__  # "src.seccheck.checks" veya "seccheck.checks"

# Eski testlerin aradığı modülleri ve yenilerini sırayla dene
for _m in (
    "basic", "network", "windows",     # eski testlerin adıyla
    "os_platform", "py_version",       # önceki gün yazdıkların
    "py_env", "system", "privileges"   # bugün eklediklerimiz
):
    _safe_import(f"{_pkg}.{_m}")

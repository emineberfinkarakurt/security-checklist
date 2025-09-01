import argparse, json, sys, os
from .core import run_checks, CheckResult
from .reporters.markdown import to_markdown
from . import checks  # import side-effect: denetimler register edilir

def run_quick_scan(
    output: str | None = None,
    format: str = "json",
    include_network: bool = False,
    include_windows: bool = False,
    network_ports = (),
    windows_probe: bool = True,
    enable_pip_audit: bool = False,
    select=None,
    exclude=None,
):
    """
    Eski testlerin beklentisine uygun hızlı tarama sarmalayıcısı.
    - output: dosya yolu (json/md)
    - include_network: True ise NET001 port kontrolü yapılır (ports parametresi kullanılır)
    - include_windows: True ise Windows güncelleme ve Defender kontrolleri yapılır
    - windows_probe: False verilirse simülasyon (deterministik PASS) döner
    """
    if not enable_pip_audit:
        exclude = (exclude or []) + ["Py003"]

    results = []

    # Kayıtlı (registry) denetimler
    results.extend(run_checks(select=select, exclude=exclude))

    # İsteğe bağlı network denetimi
    if include_network:
        try:
            from .checks.network import check_open_ports
            results.append(check_open_ports(ports=network_ports))
        except Exception as e:
            results.append(CheckResult(
                code="NET001", title="Port Taraması",
                passed=False, severity="medium",
                message=f"network check failed: {e}"
            ))

    # İsteğe bağlı Windows denetimleri
    if include_windows:
        try:
            from .checks.windows import (
                check_windows_update_service,
                check_windows_defender_status,
            )
            results.append(check_windows_update_service(probe=windows_probe))
            results.append(check_windows_defender_status(probe=windows_probe))
        except Exception as e:
            results.append(CheckResult(
                code="WIN000", title="Windows Checks",
                passed=False, severity="medium",
                message=f"windows checks failed: {e}"
            ))

    # İstenirse diske yaz
    if output:
        os.makedirs(os.path.dirname(output), exist_ok=True) if os.path.dirname(output) else None
        if format == "md":
            content = to_markdown(results)
        else:
            content = json.dumps([r.__dict__ for r in results], indent=2, ensure_ascii=False)
        with open(output, "w", encoding="utf-8") as f:
            f.write(content)

    return results

def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--format", choices=["json","md"], default="json")
    p.add_argument("--output", default=None)
    p.add_argument("--select", default=None, help="Virgülle: OS001,Py001,Py002...")
    p.add_argument("--exclude", default=None, help="Virgülle: OS002,Py003...")
    p.add_argument("--strict", action="store_true")
    p.add_argument("--enable-pip-audit", action="store_true",
                   help="Py003'ü etkinleştirir (opsiyonel)")
    args = p.parse_args(argv)

    select = args.select.split(",") if args.select else None
    exclude = args.exclude.split(",") if args.exclude else None

    if not args.enable_pip_audit:
        exclude = (exclude or []) + ["Py003"]

    results = run_checks(select=select, exclude=exclude)

    if args.format == "md":
        content = to_markdown(results)
    else:
        content = json.dumps([r.__dict__ for r in results], indent=2, ensure_ascii=False)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(content)
    else:
        print(content)

    if args.strict:
        failed = any(not r.passed for r in results)
        sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()

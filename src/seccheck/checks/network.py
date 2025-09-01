# src/seccheck/checks/network.py
import socket
from typing import Iterable, Tuple, List
from . import CheckResult


def check_open_ports(
    host: str = "127.0.0.1",
    ports: Iterable[int] = (22, 80, 443),
    timeout: float = 0.2,
) -> CheckResult:
    """
    Verilen host için belirtilen portların açık olup olmadığını hızlıca kontrol eder.
    - ports boş ise PASS döner (deterministik test için).
    """
    ports = tuple(ports)
    if not ports:
        return CheckResult(
            id="NET001",
            title=f"Port Taraması ({host})",
            status="PASS",
            message="Taranacak port yok.",
        )

    open_ports: List[int] = []

    for p in ports:
        try:
            with socket.create_connection((host, p), timeout=timeout):
                open_ports.append(p)
        except (ConnectionRefusedError, TimeoutError, OSError):
            # bağlantı kurulamadı => açık değil say
            continue

    if open_ports:
        return CheckResult(
            id="NET001",
            title=f"Port Taraması ({host})",
            status="WARN",
            message=f"Açık portlar: {', '.join(map(str, open_ports))}",
            remediation="Gereksiz açık portları kapatın veya güvenlik duvarı ile kısıtlayın.",
        )

    return CheckResult(
        id="NET001",
        title=f"Port Taraması ({host})",
        status="PASS",
        message="Açık port bulunamadı.",
    )

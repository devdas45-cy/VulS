
import socket
from config import COMMON_PORTS
from core.utils import info, warning
from urllib.parse import urlparse


def resolve_host(target):
    parsed = urlparse(target)
    hostname = parsed.netloc or parsed.path
    return hostname


def scan(target):
    info("Starting port scan...")

    hostname = resolve_host(target)

    try:
        target_ip = socket.gethostbyname(hostname)
    except socket.gaierror:
        warning("Could not resolve host.")
        return None

    open_ports = []

    for port in COMMON_PORTS:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((target_ip, port))

        if result == 0:
            warning(f"Open port detected: {port}")
            open_ports.append(port)

        sock.close()

    if open_ports:
        return {
            "ip": target_ip,
            "open_ports": open_ports
        }

    return None

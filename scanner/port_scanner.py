import socket
from concurrent.futures import ThreadPoolExecutor

def scan_port(target, port):
    try:
        s = socket.socket()
        s.settimeout(1)
        result = s.connect_ex((target, port))
        s.close()

        if result == 0:
            return port
    except:
        pass

    return None


def scan_ports(target, ports, threads):
    open_ports = []

    with ThreadPoolExecutor(max_workers=threads) as executor:
        results = executor.map(lambda p: scan_port(target, p), ports)

    for r in results:
        if r:
            open_ports.append(r)

    return open_ports
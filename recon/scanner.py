import socket

COMMON_PORTS = [21, 22, 80, 443, 8080, 8443]

def scan_ports(host, ports=COMMON_PORTS, timeout=1):
    open_ports = []
    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        if result == 0:
            open_ports.append(port)
        sock.close()
    return open_ports
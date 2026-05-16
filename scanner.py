import socket
import threading
from services import get_service

open_ports = []
lock = threading.Lock()

def scan_port(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip, port))
        if result == 0:
            with lock:
                open_ports.append({
                    "port": port,
                    "service": get_service(port),
                    "status": "Open"
                })
        sock.close()
    except:
        pass

def run_scan(ip, start_port, end_port):
    global open_ports
    open_ports = []
    threads = []

    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_port, args=(ip, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return sorted(open_ports, key=lambda x: x["port"])
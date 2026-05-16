COMMON_PORTS = {
    21:   "FTP",
    22:   "SSH",
    23:   "Telnet",
    25:   "SMTP",
    53:   "DNS",
    80:   "HTTP",
    110:  "POP3",
    135:  "RPC",
    139:  "NetBIOS",
    143:  "IMAP",
    443:  "HTTPS",
    445:  "SMB",
    3306: "MySQL",
    3389: "RDP (Remote Desktop)",
    5900: "VNC",
    8080: "HTTP Alternate",
    8443: "HTTPS Alternate"
}

def get_service(port):
    return COMMON_PORTS.get(port, "Unknown Service")
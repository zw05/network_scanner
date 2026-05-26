import socket

COMMON_PORTS = {
    20:   "FTP (Data)",
    21:   "FTP (Control)",
    22:   "SSH",
    23:   "Telnet",
    25:   "SMTP",
    53:   "DNS",
    67:   "DHCP (Server)",
    68:   "DHCP (Client)",
    80:   "HTTP",
    110:  "POP3",
    119:  "NNTP",
    123:  "NTP",
    135:  "RPC",
    139:  "NetBIOS",
    143:  "IMAP",
    194:  "IRC",
    443:  "HTTPS",
    445:  "SMB",
    389:  "LDAP",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP-Alt",
    8443: "HTTPS-Alt",
    27017:"MongoDB",
}

def get_service_name(port):
    #looks up port in a dictionary, returns the service name
    return COMMON_PORTS.get(port, "Unknown Service")

def grab_banner(host, port):
    #connects to the port, reads the response, returns the banner string
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        
        sock.connect((host,port))

        sock.send(b"GET / HTTP/1.0\r\n\r\n")

        banner = sock.recv(1024)

        return banner.decode("utf-8",errors="ignore").strip().split("\n")[0]
    except Exception:
        return None
    finally:
        sock.close()

def detect_service(host, port):
    #tries to grab banner first, if that doesn't work, then it fallsback to a lookup table
    banner = grab_banner(host, port)
    service_name = get_service_name(port)

    return (service_name, banner)
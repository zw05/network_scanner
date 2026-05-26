import socket
from concurrent.futures import ThreadPoolExecutor

def parse_ports(port_range):
    start, end = map(int, port_range.split("-"))

    return list(range(start,end+1))


def scan_port(host, port):
    # Create a socket object
    #tries to open a TCP connection to the specified host and port. 
    # If the port is open, it returns the port number, 
    # If the connection fails (e.g., due to a timeout or refusal), it returns None.
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    try:
        # Attempt to connect to the port
        result = sock.connect_ex((host, port))
        if result == 0:
            return port
    except socket.error:
        pass
    finally:
        sock.close()

    return None

def scan_host(host,port_range):
    ports = parse_ports(port_range)

    open_ports = []
    with ThreadPoolExecutor(max_workers=100) as executor:
        results = executor.map(lambda port: scan_port(host, port), ports)

    for port in results:
        if port is not None:
            open_ports.append(port)
    
    return open_ports
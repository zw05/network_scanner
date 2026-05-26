import ipaddress
import logging
from scapy.all import IP, ICMP, sr1, conf
from concurrent.futures import ThreadPoolExecutor

#silences the scapy runtime warnings
conf.verb = 0
logging.getLogger("scapy.runtime").setLevel(logging.ERROR)

def parse_network(cidr):
        if "/" not in cidr:
            return [cidr]

        #takes cidr string, and returns a list of all the ips in the network.
        try:
            network = ipaddress.ip_network(cidr, strict=False)
            return [str(ip) for ip in network.hosts()]
        except ValueError:
            print(f"Invalid CIDR notation: {cidr}")
            return []


def ping_host(ip):
        #takes an ip address, and pings it, returns ip if alive, return none if not.
        try:
            address = sr1(IP(dst=ip)/ICMP(), timeout=1, verbose=0)
        except Exception as e:
            print(f"Error occurred while pinging {ip}: {e}")
            return None
        return address.src if address else None

def sweep(cidr):
        #takes a cidr string, and pings all the ips in the network, returns a list of alive hosts.
        hosts = parse_network(cidr)

        alive_hosts = []
        with ThreadPoolExecutor(max_workers=100) as executor: #execute 100 different commapnds in parallel
            results = executor.map(ping_host, hosts)
        
        for host in results:
              if host:
                alive_hosts.append(host)
        return alive_hosts
        
    


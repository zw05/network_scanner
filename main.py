import argparse
from scanner.discovery import sweep
from scanner.portscan import scan_host
from scanner.utils import detect_service
import time
import json

def parse_args():
    parser = argparse.ArgumentParser(description="Network Scanner.")
    parser.add_argument("target", help="Target IP address or subnet to scan (e.g. 192.168.1.0/24).")
    parser.add_argument("-p", "--ports", default="1-1024", help="Port range (default: 1-1024)")
    parser.add_argument("--discover-only", action="store_true", help="Only do host discovery")
    parser.add_argument("-o", "--output", help="Save results to JSON file (e.g. results.json)")
    return parser.parse_args()


def main():
    #initialize the target (hosts) and the port ranges
    args = parse_args()
    print(f"[*] Target: {args.target}")
    print(f"[*] Ports:  {args.ports}")

    #keep a record of time started
    t0 = time.time()
    results = {
    "target": args.target,
    "hosts": [],
    "scan_time": 0
}

    #find the list of all active hosts
    hosts = sweep(args.target)
    for host in hosts:
        print(f"[+] {host} is alive")
    
    print(f"[*] Found {len(hosts)} alive hosts")

    #scan ports if discover_only is false
    if not args.discover_only:
        for host in hosts:
            print(f"\n[*] Scanning ports on {host}")
            open_ports = scan_host(host,args.ports)
    
            port_results = []
            for port in open_ports:
                service_name, banner = detect_service(host, port)
                print(f"    [+] Port {port} is open ({service_name})")
                if banner:
                    print(f"        Banner: {banner}")
                port_results.append({
                "port": port,
                "service": service_name,
                "banner": banner
                })

            results["hosts"].append({
            "ip": host,
            "open_ports": port_results
            })
    
    #log the time lapsed for the scan
    t1 = time.time()
    results["scan_time"] = round(t1 - t0, 2)
    print(f"[*] Scan completed in {t1-t0:.2f} seconds.")

    #output to a json file if requested
    if args.output:
        with open(args.output, "w") as outfile:
            json.dump(results, outfile, indent=4)
    

    return hosts


if __name__ == "__main__":
    main()

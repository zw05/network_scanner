# Network Scanner

A Python-based network scanner that performs host discovery and port scanning on a target IP or subnet.

## Features

- **Host Discovery** — ICMP ping sweep to find live hosts on a subnet
- **Port Scanning** — Concurrent TCP connect scan across a port range
- **Service Detection** — Identifies services by port lookup and banner grabbing
- **JSON Output** — Save scan results to a JSON file
- **Scan Timing** — Reports how long the scan took

## Requirements

- Python 3.8+
- Scapy — used for crafting and sending raw ICMP packets during host discovery
- [Npcap](https://npcap.com) (Windows only — required for raw packet sending)

Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

```bash
# Scan a full subnet (host discovery + port scan)
python main.py 192.168.1.0/24

# Scan a single host
python main.py 192.168.1.1

# Scan a custom port range
python main.py 192.168.1.1 -p 1-500

# Host discovery only (no port scanning)
python main.py 192.168.1.0/24 --discover-only

# Save results to a JSON file
python main.py 192.168.1.1 -p 1-1024 -o results.json
```

## Arguments

| Argument | Description |
|---|---|
| `target` | IP address or CIDR subnet (e.g. `192.168.1.0/24`) |
| `-p`, `--ports` | Port range to scan (default: `1-1024`) |
| `--discover-only` | Only perform host discovery, skip port scanning |
| `-o`, `--output` | Save results to a JSON file |

## Example Output

```
[*] Target: 192.168.1.0/24
[*] Ports:  1-1024
[+] 192.168.1.1 is alive
[+] 192.168.1.22 is alive
[*] Found 2 alive hosts

[*] Scanning ports on 192.168.1.1
    [+] Port 53 is open (DNS)
    [+] Port 80 is open (HTTP)
        Banner: HTTP/1.0 200 OK
    [+] Port 443 is open (HTTPS)
    [*] Found 3 open ports on 192.168.1.1.
[*] Scan completed in 11.16 seconds.
```

## Project Structure

```
network_scanner/
├── scanner/
│   ├── __init__.py
│   ├── discovery.py     # Ping sweep / host discovery
│   ├── portscan.py      # TCP port scanning
│   └── utils.py         # Service detection & banner grabbing
├── main.py              # CLI entry point
└── requirements.txt
```

## Legal Notice

Only scan networks and devices you own or have explicit written permission to scan. Unauthorized scanning may be illegal in your jurisdiction.

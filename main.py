from recon.subdomains import get_subdomains
from recon.scanner import scan_ports
from recon.http_info import get_http_info
from concurrent.futures import ThreadPoolExecutor, as_completed
import socket
import json
import argparse

def scan_target(sub):
    try:
        ip = socket.gethostbyname(sub)
    except socket.gaierror:
        return None

    open_ports = scan_ports(ip)
    if not open_ports:
        return None

    http_results = []
    for port in open_ports:
        if port in (80, 443, 8080, 8443):
            info = get_http_info(sub, port)
            if info:
                http_results.append({"port": port, **info})

    return {
        "subdomain": sub,
        "ip": ip,
        "open_ports": open_ports,
        "http": http_results,
    }


def parse_args():
    parser = argparse.ArgumentParser(description="Subdomain and port recon tool")
    parser.add_argument("domain", help="Target domain, e.g. example.com")
    parser.add_argument("-o", "--output", help="Output JSON file (default: <domain>_report.json)")
    parser.add_argument("-w", "--workers", type=int, default=20, help="Number of parallel workers (default: 20)")
    return parser.parse_args()


def main():
    args = parse_args()
    domain = args.domain
    output_file = args.output or f"{domain}_report.json"

    subs = get_subdomains(domain)
    print(f"Found {len(subs)} subdomains, scanning...")

    results = []

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {executor.submit(scan_target, sub): sub for sub in subs}

        for future in as_completed(futures):
            result = future.result()
            if not result:
                continue

            results.append(result)
            print(f"{result['subdomain']} ({result['ip']}) -> open ports: {result['open_ports']}")

            for h in result["http"]:
                print(f"  [{h['port']}] status={h['status']} server={h['server']} final_url={h['final_url']}")

    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\nSaved {len(results)} results to {output_file}")

if __name__ == "__main__":
    main()
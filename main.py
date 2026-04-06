from scanner.port_scanner import scan_ports
from scanner.service_detector import detect_service
from scanner.banner import grab_banner
from scanner.vuln_db import check_vulns
from utils.reporter import save_report
from utils.parser import parse_args


def parse_port_range(port_range):
    start, end = map(int, port_range.split("-"))
    return list(range(start, end + 1))


def main():
    args = parse_args()

    target = args.target
    ports = parse_port_range(args.ports)

    print(f"Scanning {target}...")

    open_ports = scan_ports(target, ports, args.threads)

    results = []

    for port in open_ports:
        service = detect_service(port)
        banner = grab_banner(target, port)
        vulns = check_vulns(banner)

        results.append({
            "port": port,
            "service": service,
            "banner": banner,
            "vulns": vulns
        })

    save_report(results)

    print("Scan completed. Reports saved in /output/")


if __name__ == "__main__":
    main()
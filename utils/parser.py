import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="Mini Nmap Scanner")

    parser.add_argument("--target", required=True, help="Target IP or domain")
    parser.add_argument("--ports", default="1-1000", help="Port range (e.g., 20-80)")
    parser.add_argument("--threads", type=int, default=50)

    return parser.parse_args()
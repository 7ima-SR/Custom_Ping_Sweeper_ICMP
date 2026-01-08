#!/usr/bin/env python3
import logging
from scapy.all import IP, ICMP, sr1, conf
import ipaddress
import time
import argparse
import termcolor
import pyfiglet
import json
from typing import List, Set

logging.getLogger("scapy.runtime").setLevel(logging.ERROR)


# ─────────────────────────────────────────────
# Banner
# ─────────────────────────────────────────────
def banner():
    ascii_banner = pyfiglet.figlet_format("ICMP SWEEPER")
    print(termcolor.colored(ascii_banner, "cyan"))
    print(termcolor.colored("Custom ICMP Ping Sweeper by Python\n", "yellow"))
    print(termcolor.colored("Developed by 7ima-SR\n", "yellow"))


# ─────────────────────────────────────────────
# Setup Scapy
# ─────────────────────────────────────────────
conf.verb = 0  # Disable Scapy warnings output


# ─────────────────────────────────────────────
# Scan a single IP
# ─────────────────────────────────────────────
def scan_ip(ip: str):
    try:
        packet = IP(dst=str(ip)) / ICMP()
        reply = sr1(packet, timeout=1)

        if reply:
            print(termcolor.colored(f"[+] {ip} is UP", "green"))
            return {"ip": str(ip), "status": "UP"}
        # else:
        #     print(termcolor.colored(f"[-] {ip} is DOWN", "red"))
        #     return {"ip": str(ip), "status": "DOWN"}

    except PermissionError:
        print(termcolor.colored(f"[!] Permission denied when scanning {ip}. Run with sudo!", "yellow"))
        return {"ip": str(ip), "status": "ERROR"}

    except Exception as e:
        print(termcolor.colored(f"[!] Error scanning {ip}: {str(e)}", "yellow"))
        return {"ip": str(ip), "status": "ERROR"}


# ─────────────────────────────────────────────
# Sweep Function
# ─────────────────────────────────────────────
def ping_sweeper(network: str):
    try:
        net = ipaddress.ip_network(network, strict=False)
    except ValueError:
        print(termcolor.colored("[!] Invalid network format. Use CIDR like 192.168.1.0/24", "red"))
        return

    print(termcolor.colored(f"[*] Starting ICMP Ping Sweep on {network}\n", "cyan"))

    results = []

    for ip in net.hosts():
        result = scan_ip(ip)
        results.append(result)

    print(termcolor.colored("\n[*] Scan completed.\n", "yellow"))

    # Save results to JSON
    with open("icmp_sweep_results.json", "w") as f:
        json.dump(results, f, indent=4)

    print(termcolor.colored("[+] Results saved to icmp_sweep_results.json", "green"))


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Custom ICMP Ping Sweeper")
    parser.add_argument("network", help="Target network (e.g., 192.168.1.0/24)")
    args = parser.parse_args()

    banner()
    ping_sweeper(args.network)

"""
Computer Networks Lab - Experiment 1
Identification of Network Hardware and Network Troubleshooting

Runs common Windows network configuration and diagnostic commands and
writes a plain-text report (network_report.txt) that can be pasted into
the day-to-day lab record sheet.

Usage:
    python network_diagnostics.py            # full run (includes tracert)
    python network_diagnostics.py --quick    # skip tracert (faster)
"""

import platform
import subprocess
import sys
from datetime import datetime

# Standard hardware identified in a small office network
HARDWARE = [
    ("NIC (Network Interface Card)", "Provides a wired/wireless network interface to a computer."),
    ("Network switch", "Connects multiple devices in the same LAN."),
    ("Router", "Connects different networks and provides Internet access."),
    ("Ethernet cable (Cat5e/Cat6)", "Carries data between computers, switches and routers."),
    ("Computer with Windows 10/11", "Used to inspect hardware and run diagnostic commands."),
    ("Command Prompt (CMD)", "Used to run network configuration and diagnostic commands."),
]

# Commands from the lab manual. The gateway address is an example and can be changed.
COMMANDS = [
    ("ipconfig /all - detailed adapter configuration", ["ipconfig", "/all"]),
    ("getmac - MAC addresses of interfaces", ["getmac"]),
    ("ping 127.0.0.1 - local TCP/IP stack", ["ping", "-n", "2", "127.0.0.1"]),
    ("ping 192.168.1.1 - default gateway (example)", ["ping", "-n", "2", "192.168.1.1"]),
    ("ping 8.8.8.8 - external reachability", ["ping", "-n", "2", "8.8.8.8"]),
    ("nslookup google.com - DNS resolution", ["nslookup", "google.com"]),
    ("tracert -d -h 4 google.com - route trace", ["tracert", "-d", "-h", "4", "google.com"]),
]


def run_command(command):
    """Run a command and return its combined output as text."""
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=40,
        )
        return (result.stdout + result.stderr).strip() or "[No output]"
    except Exception as error:  # noqa: BLE001 - diagnostic tool should not crash
        return f"[Command could not be executed: {error}]"


def main():
    quick = "--quick" in sys.argv
    lines = [
        "COMPUTER NETWORKS LAB - EXPERIMENT 1",
        "Network Hardware Identification and Troubleshooting Report",
        "=" * 62,
        f"Generated : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"System    : {platform.system()} {platform.release()}",
        "",
        "HARDWARE IDENTIFICATION",
        "-" * 62,
    ]
    for name, purpose in HARDWARE:
        lines.append(f"{name:<32} : {purpose}")

    lines += ["", "DIAGNOSTIC COMMAND OUTPUT", "-" * 62]
    for title, command in COMMANDS:
        if quick and command[0] == "tracert":
            continue
        lines += ["", f"$ {' '.join(command)}", f"# {title}", run_command(command)]

    report = "\n".join(lines)
    print(report)
    with open("network_report.txt", "w", encoding="utf-8") as report_file:
        report_file.write(report + "\n")
    print("\nReport saved to network_report.txt")


if __name__ == "__main__":
    main()

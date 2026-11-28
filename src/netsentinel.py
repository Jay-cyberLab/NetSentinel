
# =====================================================
# NETSENTINEL v1.0
# Network Reconnaissance Assistant
# Author: Your Name
# =====================================================

import subprocess
import ipaddress

from datetime import datetime
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm

from src.validator import validate_target, validate_ports
from src.reporter import save_report
from src.scanner import execute_scan

from src.interface import (
    banner,
    authorization,
    get_target,
    scan_menu,
    get_ports,
    show_message,

    show_scan_configuration,
    show_scan_results,
    ask_save_report,
    show_report_saved,
    show_scanning_status
)


# =====================================================
# SCAN ENGINE
# =====================================================

def run_scan(target, scan_type):

    ports = None

    if scan_type == "3":
        ports = get_ports()

    show_message("[+] Preparing Nmap scan...")

    with show_scanning_status():

        scan_result = execute_scan(
            target,
            scan_type,
            ports
        )

    if not scan_result["success"]:

        show_error(scan_result["error"])
        return

    scan_name = scan_result["scan_name"]
    scan_output = scan_result["output"]

    show_scan_results(scan_name, scan_output)

    show_message("[+] Scan completed!")

    if ask_save_report():

        report_path = save_report(
            target,
            scan_name,
            scan_output,
            "Completed"
        )

        if report_path:
            show_report_saved(report_path)
        else:
            show_error("Report could not be saved.")
# =====================================================
# MAIN PROGRAM
# =====================================================


def main():

    banner()

    if not authorization():
        return

    target = get_target()

    if not validate_target(target):

        show_error("Invalid IP address.")
        return

    show_message(f"[+] Target accepted: {target}")

    while True:

        choice = scan_menu()

        if choice in ["1", "2", "3"]:

            run_scan(target, choice)

        elif choice == "4":

            show_message("[+] NetSentinel shutting down.")
            break


# =====================================================
# PROGRAM ENTRY POINT
# =====================================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        show_error("Program Interrupted by User.")


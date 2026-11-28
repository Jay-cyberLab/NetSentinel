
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

# =====================================================
# CONFIGURATION
# =====================================================

console = Console()

VERSION = "1.0"


# =====================================================
# TERMINAL BANNER
# =====================================================

def banner():

    console.clear()

    banner_text = """
    ███╗   ██╗███████╗████████╗
    ████╗  ██║██╔════╝╚══██╔══╝
    ██╔██╗ ██║█████╗     ██║
    ██║╚██╗██║██╔══╝     ██║
    ██║ ╚████║███████╗   ██║
    ╚═╝  ╚═══╝╚══════╝   ╚═╝

         NETSENTINEL v1.0
    Network Reconnaissance Assistant
    """

    console.print(
        Panel(
            banner_text,
            border_style="bright_cyan",
            title="[bold green]AUTHORIZED SECURITY TOOL[/bold green]",
            subtitle="[dim]Python + Nmap[/dim]"
        )
    )

    console.print("[bold green][+] System:[/bold green] Kali Linux")
    console.print("[bold green][+] Engine:[/bold green] Nmap")
    console.print("[bold green][+] Status:[/bold green] Ready\n")


# =====================================================
# AUTHORIZATION
# =====================================================

def authorization():

    console.print(
        Panel(
            "[bold yellow]Only scan systems you own "
            "or have explicit permission to assess.[/bold yellow]",
            title="Authorization Notice",
            border_style="yellow"
        )
    )

    permission = Prompt.ask(
        "Do you have authorization? Type YES"
    )

    if permission == "YES":

        console.print(
            "[bold green][+] Authorization confirmed.[/bold green]"
        )

        return True

    console.print(
        "[bold red][!] Authorization denied. Exiting.[/bold red]"
    )

    return False


# =====================================================
# SCAN ENGINE
# =====================================================

def run_scan(target, scan_type):

    ports = None

    if scan_type == "3":

        ports = Prompt.ask(
            "Enter ports (example: 22,80,443)"
        ).strip()

    try:

        scan_result = execute_scan(
            target,
            scan_type,
            ports
        )

    except Exception as error:

        console.print(f"[bold red][!] Unexpected error: {error}[/bold red]")
        return

    if not scan_result["success"]:

        console.print(
            f"\n[bold red][!] Scan failed: "
            f"{scan_result['error']}[/bold red]"
        )

        return

    scan_name = scan_result["scan_name"]
    scan_output = scan_result["output"]

    console.print(
        Panel(
            scan_output or "No output returned.",
            title=f"{scan_name} Results",
            border_style="green"
        )
    )

    console.print(
        "[bold green][+] Scan completed![/bold green]"
    )

    if Confirm.ask("\nSave scan report?", default=True):

        report_path = save_report(
            target,
            scan_name,
            scan_output,
            "Completed"
        )

        if report_path:

            console.print(
                f"[bold green][+] Report saved: {report_path}[/bold green]"
            )

'''
def run_scan(target, scan_type):

    console.print(
        "\n[bold cyan][+] Preparing Nmap scan...[/bold cyan]"
    )

    if scan_type == "1":

        command = ["nmap", "-F", target]

        scan_name = "Quick Scan"

    elif scan_type == "2":

        command = ["nmap", "-sV", target]

        scan_name = "Service and Version Detection"

    elif scan_type == "3":

        ports = Prompt.ask(
            "Enter ports (example: 22,80,443)"
        ).strip()

        if not validate_ports(ports):

            console.print(
                "[bold red][!] Invalid port numbers.[/bold red]"
            )

            return

        ports = ",".join(
            str(int(port.strip()))
            for port in ports.split(",")
        )

        command = ["nmap", "-p", ports, target]

        scan_name = "Custom Port Scan"

    else:

        console.print("[red][!] Invalid scan selection.[/red]")

        return

    console.print(
        Panel(
            f"[bold cyan]Target:[/bold cyan] {target}\n"
            f"[bold cyan]Scan Type:[/bold cyan] {scan_name}",
            title="Scan Configuration",
            border_style="cyan"
        )
    )

    console.print(
        "[bold green][+] Starting Nmap...[/bold green]"
    )

    try:

        with console.status(
            "[bold cyan]Nmap is scanning...[/bold cyan]",
            spinner="dots"
        ):

            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=300
            )

        if result.returncode == 0:

            console.print(
                "\n[bold green][+] Scan completed![/bold green]"
            )

            scan_output = result.stdout

            console.print(
                Panel(
                    scan_output or "No output returned.",
                    title="Nmap Results",
                    border_style="green"
                )
            )

            if Confirm.ask("\nSave scan report?", default=True):

                report_path = save_report(
                        target,
                        scan_name,
                        scan_output,
                        "completed"
                    )
                if report_path:
                    console.print(
                            f"\n[bold green][+] Report saved: {report_path}[/bold green]"
                        )

        else:

            console.print(
                "[bold red][!] Nmap encou'''

# =====================================================
# SCAN MENU
# =====================================================

def scan_menu():

    table = Table(
        title="NETSENTINEL SCAN MENU",
        border_style="cyan",
        show_header=True
    )

    table.add_column("Option", style="bold green")

    table.add_column("Scan Type", style="white")

    table.add_column("Description", style="dim")

    table.add_row(
        "1",
        "Quick Scan",
        "Scan commonly used ports"
    )

    table.add_row(
        "2",
        "Service Detection",
        "Identify services and versions"
    )

    table.add_row(
        "3",
        "Custom Port Scan",
        "Scan selected ports"
    )

    table.add_row(
        "4",
        "Exit",
        "Close NetSentinel"
    )

    console.print(table)

    choice = Prompt.ask(
        "\n[bold cyan]Select an option[/bold cyan]",
        choices=["1", "2", "3", "4"]
    )

    return choice


# =====================================================
# MAIN PROGRAM
# =====================================================

def main():

    banner()

    if not authorization():

        return

    target = Prompt.ask(
        "\n[bold cyan]Enter target IP address[/bold cyan]"
    ).strip()

    if not validate_target(target):

        return

    console.print(
        f"\n[bold green][+] Target accepted: {target}[/bold green]"
    )

    while True:

        choice = scan_menu()

        if choice in ["1", "2", "3"]:

            run_scan(target, choice)

        elif choice == "4":

            console.print(
                "\n[bold green][+] NetSentinel shutting down.[/bold green]"
            )

            break


# =====================================================
# PROGRAM ENTRY POINT
# =====================================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        console.print(
            "\n[bold yellow][!] Program interrupted by user.[/bold yellow]"
        )


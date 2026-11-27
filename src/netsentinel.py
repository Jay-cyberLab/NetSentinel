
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
# TARGET VALIDATION
# =====================================================

def validate_target(target):

    try:

        ipaddress.ip_address(target)
        return True

    except ValueError:

        console.print(
            "[bold red][!] Invalid IP address.[/bold red]"
        )

        return False


# =====================================================
# PORT VALIDATION
# =====================================================

def validate_ports(ports):

    try:

        port_list = ports.split(",")

        if not port_list:
            return False

        for port in port_list:

            port_number = int(port.strip())

            if not 1 <= port_number <= 65535:
                return False

        return True

    except ValueError:

        return False


# =====================================================
# REPORT GENERATOR
# =====================================================

def save_report(target, scan_name, scan_output, status):

    project_dir = Path(__file__).resolve().parent.parent

    report_dir = project_dir / "reports"

    report_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    filename = f"netsentinel_{timestamp}.txt"

    report_path = report_dir / filename

    report_content = f"""
=======================================================
                 NETSENTINEL v{VERSION}
             Network Reconnaissance Report
=======================================================

Target          : {target}
Scan Type       : {scan_name}
Date and Time   : {timestamp}
Scan Status     : {status}

------------------- SCAN RESULTS ----------------------

{scan_output}

=======================================================
             End of NetSentinel Report
=======================================================
"""

    try:

        with report_path.open("w", encoding="utf-8") as file:

            file.write(report_content)

        console.print(
            f"\n[bold green][+] Report saved:[/bold green] {report_path}"
        )

    except OSError as error:

        console.print(
            f"[bold red][!] Report saving failed: {error}[/bold red]"
        )


# =====================================================
# SCAN ENGINE
# =====================================================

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

                save_report(
                    target,
                    scan_name,
                    scan_output,
                    "Completed"
                )

        else:

            console.print(
                "[bold red][!] Nmap encountered an error.[/bold red]"
            )

            console.print(result.stderr or result.stdout)

    except subprocess.TimeoutExpired:

        console.print(
            "[bold red][!] Scan timed out after 300 seconds.[/bold red]"
        )

    except FileNotFoundError:

        console.print(
            "[bold red][!] Nmap is not installed.[/bold red]"
        )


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


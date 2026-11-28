
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm


console = Console()


def banner():

    console.clear()

    banner_text = """
    ███╗   ██╗███████╗████████╗
    ████╗  ██║██╔════╝╚══██╔══╝
    ██╔██╗ ██║█████╗     ██║
    ██║╚██╗██║╚███╗     ██║
    ██║ ╚████║███████╗   ██║
    ╚═╝  ╚═══╝╚════╝    ╚═╝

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


def get_target():

    return Prompt.ask(
        "\n[bold cyan]Enter target IP address[/bold cyan]"
    ).strip()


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

    return Prompt.ask(
        "\n[bold cyan]Select an option[/bold cyan]",
        choices=["1", "2", "3", "4"]
    )

def confirm_target(target, resolved_ip):
    console.print(
            Panel(
                f"[bold]Original target:[/bold] {target}\n"
                f"[bold]Resolved IP:[/bold] {resolved_ip}",
                title = "Target Confirmation",
                border_style = "cyan"
            )
        )

    return Confirm.ask(
            "[bold yellow]Do you want to scan this target?[/bold yellow]",
            default = False
        )


def get_ports():

    return Prompt.ask(
        "Enter ports (example: 22,80,443)"
    ).strip()


def show_message(message, style="green"):

    console.print(f"[bold {style}]{message}[/bold {style}]")


def show_scan_configuration(target, scan_name):

    console.print(
        Panel(
            f"[bold cyan]Target:[/bold cyan] {target}\n"
            f"[bold cyan]Scan Type:[/bold cyan] {scan_name}",
            title="Scan Configuration",
            border_style="cyan"
        )
    )


def show_scan_results(scan_name, output):

    console.print(
        Panel(
            output or "No output returned.",
            title=f"{scan_name} Results",
            border_style="green"
        )
    )


def ask_save_report():

    return Confirm.ask(
        "\nSave scan report?",
        default=True
    )


def show_report_saved(path):

    show_message(f"[+] Report saved: {path}")


def show_error(message):

    console.print(
        f"[bold red][!] {message}[/bold red]"
    )


def show_scanning_status():

    return console.status(
        "[bold cyan]Nmap is scanning...[/bold cyan]",
        spinner="dots"
    )


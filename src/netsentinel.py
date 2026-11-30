
from src.interface import (
    banner,
    authorization,
    get_target,
    scan_menu,
    get_ports,
    show_message,
    show_error,
    show_scan_results,
    ask_save_report,
    show_report_saved,
    show_scanning_status,
    confirm_target
)

from src.scanner import execute_scan
from src.validator import validate_target
from src.resolver import resolve_target
from src.reporter import save_report


def run_scan(original_target,target, scan_type):
    ports = None

    if scan_type == "3":
        ports = get_ports()

    show_message("[+] Preparing scan...")

    with show_scanning_status():
        scan_result = execute_scan(target, scan_type, ports)

    if not scan_result["success"]:
        show_error(scan_result["error"])
        return

    scan_name = scan_result["scan_name"]
    scan_output = scan_result["output"]

    show_scan_results(scan_name, scan_output)
    show_message("[+] Scan completed successfully.")

    if ask_save_report():
        report_path = save_report(
            original_target,
            target,
            scan_name,
            scan_output,
            "Successful"
        )

        if report_path:
            show_report_saved(report_path)
        else:
            show_error("Unable to save the scan report.")


def main():
    banner()

    if not authorization():
        return

    original_target = get_target()

    if not validate_target(original_target):
        show_error("Invalid IP address or hostname.")
        return

    resolved_ip = resolve_target(original_target)

    if not resolved_ip:
        show_error(
            "Unable to resolve target. Check the hostname or DNS connection."
        )
        return

    show_message(f"[+] Original target: {original_target}")
    show_message(f"[+] Resolved IP: {resolved_ip}")

    if not confirm_target(original_target, resolved_ip):
        show_message("[!] Scan cancelled by user.")
        return

    target = resolved_ip

    while True:
        choice = scan_menu()

        if choice in ["1", "2", "3","4","5","6","7"]:
            run_scan(original_target, target, choice)

        elif choice == "8":
            show_message("[+] NetSentinel shutting down.")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        show_error("Program interrupted by user.")


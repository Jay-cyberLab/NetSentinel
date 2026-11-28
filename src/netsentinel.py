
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
    show_scanning_status
)

from src.scanner import execute_scan
from src.validator import validate_target
from src.reporter import save_report


def run_scan(target, scan_type):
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


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        show_error("Program interrupted by user.")


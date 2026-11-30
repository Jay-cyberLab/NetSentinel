
import subprocess
from src.validator import validate_ports


def build_command(target, scan_type, ports=None):

    if scan_type == "1":
        command = ["nmap", "-F", target]
        scan_name = "Quick Scan"

    elif scan_type == "2":
        command = ["nmap", "-sV", target]
        scan_name = "Service and Version Detection"

    elif scan_type == "3":
        if not ports or not validate_ports(ports):
            raise ValueError("Invalid port numbers")

        ports = ",".join(
            str(int(port.strip())) for port in ports.split(",")
        )

        command = ["nmap", "-p", ports, target]
        scan_name = "Custom Port Scan"

    elif scan_type == "4":
        command = ["nmap", "-sT", target]
        scan_name = "TCP Connect Scan"

    elif scan_type == "5":
        command = ["nmap", "-sS", target]
        scan_name = "SYN Scan"

    elif scan_type == "6":
        command = ["nmap", "-A", target]
        scan_name = "Aggressive Detection"

    elif scan_type == "7":
        command = ["nmap", "-p-", target]
        scan_name = "All TCP ports Scan"
    else:
        raise ValueError("Invalid scan selection")

    return command, scan_name


def execute_scan(target, scan_type, ports=None):

    try:
        command, scan_name = build_command(
            target,
            scan_type,
            ports
        )

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=300,
            check=False
        )

        if result.returncode == 0:
            return {
                "success": True,
                "scan_name": scan_name,
                "output": result.stdout,
                "error": "",
                "returncode": result.returncode
            }

        error_message = (
            result.stderr.strip()
            or result.stdout.strip()
            or f"Nmap exited with code {result.returncode}"
        )

        if scan_type == "5":
            error_message += (
                "\n[!] SYN scans generally require root privileges. "
                "Try running NetSentinel with sudo."
            )

        return {
            "success": False,
            "scan_name": scan_name,
            "output": result.stdout,
            "error": error_message,
            "returncode": result.returncode
        }

    except ValueError as error:
        return {
            "success": False,
            "scan_name": "Unknown",
            "output": "",
            "error": str(error),
            "returncode": None
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "scan_name": "Unknown",
            "output": "",
            "error": "Scan timed out after 300 seconds.",
            "returncode": None
        }

    except FileNotFoundError:
        return {
            "success": False,
            "scan_name": "Unknown",
            "output": "",
            "error": "Nmap is not installed or not found in PATH.",
            "returncode": None
        }

    except OSError as error:
        return {
            "success": False,
            "scan_name": "Unknown",
            "output": "",
            "error": f"System execution error: {error}",
            "returncode": None
        }

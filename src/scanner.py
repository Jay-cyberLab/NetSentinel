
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

        # Normalize port input
        ports = ",".join(
            str(int(port.strip()))
            for port in ports.split(",")
        )

        command = ["nmap", "-p", ports, target]
        scan_name = "Custom Port Scan"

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

        return {
            "success": result.returncode == 0,
            "scan_name": scan_name,
            "output": result.stdout,
            "error": result.stderr,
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
            "error": "Scan timed out after 300 seconds",
            "returncode": None
        }

    except FileNotFoundError:

        return {
            "success": False,
            "scan_name": "Unknown",
            "output": "",
            "error": "Nmap is not installed or not found",
            "returncode": None
        }



import os
import sys
import ipaddress
import subprocess

# ==========================================
# NETSENTINEL v1.0
# Network Reconnaissance Assistant
# ==========================================

# Terminal colors using ANSI escape codes
GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def banner():

    os.system("clear")

    print(CYAN + "=" * 55)

    print("""
    _   __     __  _____            __  _ __       __
   / | / /__  / /_/ ___/___  ____  / /_(_) /______/ /
  /  |/ / _ \\/ __/\\__ \\/ _ \\/ __ \\/ __/ / __/ ___/ /
 / /|  /  __/ /_ ___/ /  __/ / / / /_/ / /_/ /__/ /
/_/ |_/\\___/\\__//____/\\___/_/ /_/\\__/_/\\__/\\___/_/
    """)

    print("             NETSENTINEL v1.0")
    print("       Network Reconnaissance Assistant")

    print("=" * 55 + RESET)

    print(GREEN + "[+] System: Kali Linux")
    print("[+] Engine: Nmap")
    print("[+] Status: Initializing..." + RESET)

def authorization():

    print(YELLOW + "\n[!] AUTHORIZATION NOTICE" + RESET)

    print("Only scan system you own or")
    print("have explicit permission to assess.\n")

    permission = input("Do you have authorizaton? Type YES: ")

    if permission.lower() == "yes":
        print(GREEN + "\n[+] Authorization confirmed." + RESET)
        return True
    print(RED + "\n[!] Authoriztion denined. Exiting." + RESET)
    return False

def validate_target(target):

    try:
        ipaddress.ip_address(target)
        return True

    except ValueError:
        print(RED + "[!] Invalid IP address." + RESET)
        return False


def run_scan(target, scan_type):

    print(CYAN + "\n[+] Preparing Nmap Scan........" + RESET)

    # Select scan arguments
    if scan_type == "1":
        command = ["nmap", "-F", target]
        scan_name = "Quick Scan"
    elif scan_type == "2":
        command = ["nmap", "-sV", target]
        scan_name = "Service Detection"
    elif scan_type == "3":
        ports = input("\n[?] Enter ports (example:22,80,443): ").strip()

        if not validate_ports(ports):
            print(RED + "[!] Invalid Port numbers." + RESET)
            return

        #normalize port input
        ports = ",".join(
                str(int(port.strip()))
                for port in ports.split(",")
            )

        command = ["nmap", "-p", ports, target]
        scan_name = "Custom Port Scan"

    else:
        print(RED + "[!] Invalid scan detection" + RESET)
        return

    print(f"\n[+] Scan Type: {scan_name}")
    print(f"[+] Target: {target}")
    print(f"[+] Executing Nmap...\n")

    try:
        result = subprocess.run(
                command,
                capture_output = True,
                text = True,
                timeout = 300
            )
        if result.returncode == 0:
            print(GREEN + "[+] Scan Completed" + RESET)
            print("\n" + result.stdout)
        else:
            print(RED + "[!] Nmap encountered an error." + RESET)
            print(result.stderr)

    except subprocess.TimeoutExpired:
        print(RED + "[!] Nmap encountered an error." + RESET)
    except FileNotFoundError:
        print(RED + "[!] Nmap is not Installed." + RESET)


def scan_menu():
    print(CYAN + "\n=================== SCAN MENU =====================" + RESET)

    print("1. Quick Scan")
    print("2. Service and Version Detection")
    print("3. Custom Port Scan")
    print("4. Exit")

    print("=" * 32)

    choice = input("\n[?] Select scan option: ")

    return choice


def validate_ports(ports):

    try:
        port_list = ports.split(",")
        
        for port in port_list:
            port_number = int(port.strip())

            if port_number < 1 or port_number > 65535:
                return False
        return True
    except ValueError:
        return False

def main():

    banner()
    if not authorization():
        return

    target = input("\n[?] Enter target IP address: ").strip()

    if not validate_target(target):
        return

    print(GREEN + f"\n[+] Target accepted: {target}" + RESET)
    

    while True:

        choice = scan_menu()

        if choice in ["1","2","3"]:
            run_scan(target, choice)
        elif choice == "4":
            print("\n[+] NetSentinel shutting down.")
            break
        else:
            print(RED + "[!] Invalid menu Option." + RESET)


if __name__ == "__main__":
    main()




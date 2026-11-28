import socket

def resolve_target(target):
    try:
        results = socket.getaddrinfo(
                target,
                None,
                family = socket.AF_INET,
                type = socket.SOCK_STREAM
            )
        ip_address = results[0][4][0]

        return ip_address

    except socket.gaierror:
        return None

if __name__ == "__main__":
    target = input("Enter domain: ")
    result = resolve_target(target)

    if result:
        print(f"[+] Resolved IP: {result}")
    else:
        print("[!] DNS resolution failed.")

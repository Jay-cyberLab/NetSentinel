import ipaddress
import re

def validate_target(target):

    target = target.strip()

    if not target:
        return False

    # Check whether the target is an IP address
    try:
        ipaddress.ip_address(target)
        return True
    except ValueError:
        pass

    # Check whether the target is a vaild hostname

    if len(target) > 253:
        return False

    hostname_pattern = (
            r"^(?=.{1,253}$)"
            r"(?:[a-zA-Z0-9]"
            r"(?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)*"
            r"[a-zA-Z0-9]"
            r"(?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?$"
        )
    
    return bool(re.match(hostname_pattern, target))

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


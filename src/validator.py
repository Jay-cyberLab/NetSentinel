import ipaddress

def validate_target(target):

    try:
        ipaddress.ip_address(target)
        return True
    except ValueError:
        return False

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


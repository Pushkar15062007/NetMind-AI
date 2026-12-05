import ipaddress

def calculate_subnet(cidr_str: str) -> dict:
    """
    Subnet Calculator Engine using Python standard library ipaddress.
    Computes Network ID, Broadcast, Subnet Mask, Wildcard Mask, Usable Host Range, and Total Usable Hosts.
    """
    try:
        net = ipaddress.IPv4Network(cidr_str.strip(), strict=False)
        total_ips = net.num_addresses

        if total_ips > 2:
            first_host = str(net.network_address + 1)
            last_host = str(net.broadcast_address - 1)
            usable_hosts = total_ips - 2
        elif total_ips == 2:  # /31 point-to-point RFC 3021
            first_host = str(net.network_address)
            last_host = str(net.broadcast_address)
            usable_hosts = 2
        else:  # /32 single host
            first_host = str(net.network_address)
            last_host = str(net.network_address)
            usable_hosts = 1

        # Wildcard mask calculation
        mask_octets = [int(x) for x in str(net.netmask).split('.')]
        wildcard = '.'.join([str(255 - o) for o in mask_octets])

        return {
            "success": True,
            "input": cidr_str,
            "network_address": str(net.network_address),
            "broadcast_address": str(net.broadcast_address),
            "netmask": str(net.netmask),
            "wildcard_mask": wildcard,
            "prefix_length": net.prefixlen,
            "total_addresses": total_ips,
            "usable_hosts": usable_hosts,
            "usable_host_range": f"{first_host} - {last_host}",
            "ip_class": "Class A" if net.network_address < ipaddress.IPv4Address("128.0.0.0") else ("Class B" if net.network_address < ipaddress.IPv4Address("192.0.0.0") else "Class C"),
            "is_private": net.is_private
        }
    except Exception as e:
        return {
            "success": False,
            "input": cidr_str,
            "error": f"Invalid CIDR/IP format: {str(e)}"
        }

from netmiko import ConnectHandler
import xmltodict
from rich import print as rprint
from inv import DEVICES
from ipaddress import ip_network, ip_address

target = input("Enter the IP Address you wish to locate: ")
ipaddr = ip_address(target)

def gather_juniper_routing(host, username, password):
    with ConnectHandler(
        device_type="juniper_junos",
        host=host,
        username=username,
        password=password,
        port=22,
    ) as conn:
        routes_xml = conn.send_command(command_string="show route terse | display xml")
        return xmltodict.parse(routes_xml)["rpc-reply"]['route-information']['route-table'][0]['rt']

def parse_junos(hostname, routes_xml):
    unreachable = True
    for x in routes_xml:
        route = x["rt-destination"]
        if ipaddr in ip_network(route):
            unreachable = False
            if x["rt-entry"]["protocol-name"] == "Direct":
                next_hop = x["rt-entry"]["nh"]["via"]
                rprint(f"{hostname} is directly connect to {target} via {next_hop}")
            elif x["rt-entry"]["protocol-name"] == "Local":
                rprint(f"{target} is configured on {hostname}")
            elif x["rt-entry"]["protocol-name"] in ("OSPF", "BGP"):
                source_protocol = x["rt-entry"]["protocol-name"]
                if "nh" in x["rt-entry"]:
                    next_hop = x["rt-entry"]["nh"]
                    if isinstance(next_hop, list):
                        for hop in next_hop:
                            rprint(f"{hostname} can reach {route} via {hop['to']} ({source_protocol})")
                    elif isinstance(next_hop, dict):
                        rprint(f"{hostname} can reach {route} via {next_hop['to']} ({source_protocol})")

    if unreachable:
        rprint(f"{hostname} cannpt reach {target}")



def main():
    for device in DEVICES:
        hostname = device["hostname"]
        host = device["host"]
        username = device["username"]
        password = device["password"]
        device_type = device["device_type"]
        if device_type == "juniper_junos":
            routes_xml = gather_juniper_routing(
                host=host, username=username, password=password)
            parse_junos(hostname, routes_xml)
        #    rprint(routes_xml)

        elif device_type == "cisco_ios":
            routes_dict = gather_cisco_routing(
                host=host, username=username, password=password
            )
    


if __name__ == "__main__":
    main()
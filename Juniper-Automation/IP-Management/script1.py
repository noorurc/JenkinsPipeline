from netmiko import ConnectHandler
import xmltodict
from rich import print as rprint
from inv import DEVICES
import ipaddress
from collections import defaultdict

ip_addy = []

def connect_junos_devices(host: str, username:str, password:str) -> str:
    with ConnectHandler(
        device_type="juniper_junos",
        host=host,
        username=username,
        password=password,
        port=22,
    ) as conn:
        interface_xml = conn.send_command(command_string="show configuration interfaces | display xml")
        return interface_xml

def connect_cisco_devices(host: str, username:str, password:str) -> str:
    with ConnectHandler(
        device_type="cisco_ios",
        host=host,
        username=username,
        password=password,
        port=22,
    ) as conn:
        cisco_interface_xml = conn.send_command(command_string="show ip int brief", use_genie=True)
        rprint(cisco_interface_xml)

def parse_junos(hostname: str, interfaces_xml: str) -> None:
    result_dict = xmltodict.parse(interfaces_xml)
    interfaces = result_dict["rpc-reply"]["configuration"]["interfaces"]["interface"]
    for intf in interfaces:
        try:
            addresses = intf["unit"]
            if isinstance(addresses, list):
                rprint(f"this interface { intf["name"] } on {hostname} is a subinterface")
            else:
                address = addresses["family"]["inet"]["address"]["name"]
                address = ipaddress.IPv4Address(address.split("/")[0])
                rprint(f"this interface { intf["name"] } on this {hostname} address {address}")
                ip_addy.append({hostname: str(address)})
        except KeyError:
            pass

def main() -> None:
    for device in DEVICES:
        hostname = device["hostname"]
        host = device["host"]
        username = device["username"]
        password = device["password"]
        device_type = device["device_type"]
        if device_type == "juniper_junos":
            interfaces_xml = connect_junos_devices(host=host, username=username, password=password)
            parse_junos(hostname, interfaces_xml)
        elif device_type == "cisco_ios":
            connect_cisco_devices(host=host, username=username, password=password)
 #   rprint(ip_addy)

    ip_dictionary = defaultdict(list)

    for dictionary in ip_addy:
        for k, v in dictionary.items():
            ip_dictionary[v].append(k)

    duplicate_dict = {}
    for k, v in ip_dictionary.items():
        if len(v) > 1:
            duplicate_dict[k] = v

    if duplicate_dict:
        rprint(duplicate_dict)
    else:
        rprint("[red]There are no duplicate IP Addresses :-)")     

if __name__ == "__main__":
    main()
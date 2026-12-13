from napalm import get_network_driver
from rich import print as rprint
from inventory import DEVICES

def main():
    for device in DEVICES:
        hostname = device["hostname"]
        username = device["username"]
        password = device["password"]
        platform = device["platform"]
        if platform == "cisco":
            connect_cisco(hostname, username, password)
        elif platform == "juniper":
            connect_juniper(hostname, username, password)
        else:
            print("sorry, please select Cisco or Juniper platform")

def connect_cisco(hostname, username, password):
    cisco_device = get_network_driver("ios")
    with cisco_device(hostname=hostname, username=username, password=password) as conn:
        result = conn.get_facts()
    getter_parser_printer(result)

def connect_juniper(hostname, username, password):
    juniper_device = get_network_driver("junos")
    with juniper_device(hostname=hostname, username=username, password=password) as conn:
        result = conn.get_facts()
    getter_parser_printer(result)

def getter_parser_printer(result):
    hostname = result["hostname"]
    serial_number = result["serial_number"]
    vendor = result["vendor"]
    uptime = result["uptime"]
    rprint(f"{hostname} has serial {serial_number} with an uptime of {uptime}")

main()
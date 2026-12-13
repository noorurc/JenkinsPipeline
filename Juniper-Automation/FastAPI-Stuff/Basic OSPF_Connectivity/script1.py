from netmiko import ConnectHandler
from rich import print as rprint
import xmltodict

from inv import DEVICES

def gather_ospf(host, username, password):
    with ConnectHandler(
        device_type="juniper_junos",
        host=host,
        username=username,
        password=password,
        port=22,
    ) as conn:
        ospf_xml = conn.send_command(command_string="show ospf interface detail | display xml")
        rprint(xmltodict.parse(ospf_xml))

def main():
    for device in DEVICES:
        hostname = device["hostname"]
        host = device["host"]
        username = device["username"]
        password = device["password"]
    gather_ospf(host=host, username=username, password=password)

main()
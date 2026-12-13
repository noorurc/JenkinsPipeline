from nornir import InitNornir
from nornir_netmiko.tasks import netmiko_send_command
import ipaddress
import xmltodict
from rich import print as rprint
from collections import defaultdict


nr = InitNornir(config_file="config.yaml")

ip_addy = []

def connect_junos(task):
    junos_results = task.run(task=netmiko_send_command, 
                            command_string="show configuration interfaces | display xml").result
    parse_junos(task, junos_results)

def parse_junos(task, junos_results):
    result_dict = xmltodict.parse(junos_results)
    interfaces = result_dict["rpc-reply"]["configuration"]["interfaces"]["interface"]
    for intf in interfaces:
        try:
            addresses = intf["unit"]
            if isinstance(addresses, list):
                rprint(f"this interface { intf["name"] } on {task.host["device_name"]} is a subinterface")
            else:
                address = addresses["family"]["inet"]["address"]["name"]
                address = ipaddress.IPv4Address(address.split("/")[0])
                rprint(f"this interface { intf["name"] } on this {task.host["device_name"]} address {address}")
                ip_addy.append({task.host["device_name"]: str(address)})
        except KeyError:
            pass


junos_nr = nr.filter(platform="juniper_junos")
juniper_results = junos_nr.run(task=connect_junos)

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
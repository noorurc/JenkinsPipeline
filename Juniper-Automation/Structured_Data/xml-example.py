from netmiko import ConnectHandler
import xmltodict
from rich import print as rprint

my_device = {
    "device_type": "juniper",
    "host": "192.168.83.131",
    "username": "noorur",
    "password": "Juniper123",
    "port": 22,
    }

with ConnectHandler(**my_device) as conn:
    result = conn.send_command(command_string="show interfaces terse | display xml")
    dict_result = xmltodict.parse(result)
interfaces = dict_result["rpc-reply"]["interface-information"]["physical-interface"]
for x in interfaces:
    rprint(x["name"])
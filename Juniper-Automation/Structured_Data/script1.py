from netmiko import ConnectHandler
import json
from rich import print as rprint

my_device = {
    "device_type": "juniper",
    "host": "192.168.83.132",
    "username": "noorur",
    "password": "Juniper123",
    "port": 22,
    }

with ConnectHandler(**my_device) as conn:
    result = conn.send_command(command_string="show ldp neighbor | display json")
    dict_result = json.loads(result)
result = dict_result
rprint(result)
import json
from netmiko import ConnectHandler
from rich import print as rprint

def connect_junos():
    my_device = {
    "device_type": "juniper",
    "host": "192.168.83.131",
    "username": "noorur",
    "password": "Juniper123",
    "port": 22,
    }

    conn = ConnectHandler(**my_device)
    result = conn.send_command("show ospf neighbor")
   # result1 = json.loads(result)
    parse_ospf(result)

def parse_ospf(result1):
    state = result1["ospf-neighbor-information"]["ospf-neighbor"]["ospf-neighbor-state"]
    if state == "Full":
        return f"OSPF Adjacency is fully established on R1"
    else:
        return f"OSPF Adjacency is NOT fully established on R1"

pretty_result = connect_junos()
from netmiko import ConnectHandler
import json
from rich import print as rprint

def test_full():
	conn = ConnectHandler(
		device_type="juniper_junos",
        ip="192.168.83.131",
        username="noorur",
        password="Juniper123",)
	result = conn.send_command(command_string="show ospf neighbor 192.168.12.2 | display json")
	dict_result = json.loads(result)
	assert dict_result["ospf-neighbor-information"]["ospf-neighbor"]["ospf-neighbor-state"] == "Full"
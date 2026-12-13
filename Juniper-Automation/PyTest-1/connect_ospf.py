from netmiko import ConnectHandler
import json
from rich import print as rprint
import xmltodict

def connect_blah():
	conn = ConnectHandler(
		device_type="juniper_junos",
        ip="192.168.83.131",
        username="noorur",
        password="Juniper123",)
	result = conn.send_command(command_string="show ospf neighbor | display xml")
	dict_result = xmltodict.parse(result)
	rprint(dict_result)

connect_blah()
from netmiko import ConnectHandler
import json
import pytest

@pytest.fixture()
def get_communities():
	conn = ConnectHandler(
		device_type="juniper_junos",
        ip="192.168.83.131",
        username="noorur",
        password="Juniper123",)
	result = conn.send_command(command_string="show configuration snmp | display json")
	dict_result = json.loads(result)
	communities = dict_result['configuration']['snmp']['community']
	return communities

def test_length(get_communities):
	for community in get_communities:
		community_name = community["name"]
		assert (5 <= len(community_name) <= 10), f"Community {community_name} is not between 5 & 10"

def test_digits(get_communities):
	for community in get_communities:
		community_name = community["name"]
		for character in community_name:
			if character.isdigit():
				assert False, f"community {community_name} contains a digit"
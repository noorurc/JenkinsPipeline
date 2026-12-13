from netmiko import ConnectHandler

my_device = {
    "device_type": "juniper",
    "host": "192.168.83.131",
    "username": "noorur",
    "password": "Juniper123",
    "port": 22,
    }

conn = ConnectHandler(**my_device)

my_list_of_configs = ["set system host-name NETMIKO-R1", "set snmp community NETMIKO", "commit"]

result = conn.send_command(command_string="show configuration | display set")

print(result)
from netmiko import ConnectHandler

my_device = {
    "device_type": "juniper",
    "host": "192.168.83.132",
    "username": "noorur",
    "password": "Juniper123",
    "port": 22,
    }

conn = ConnectHandler(**my_device)

result = conn.send_config_from_file(config_file="R2.cfg")

print(result)
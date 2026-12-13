from napalm import get_network_driver
from rich import print as rprint

juniper_device = get_network_driver("junos")

my_device = juniper_device(hostname="192.168.83.131", username="noorur", password="Juniper123")

my_device.open()
results = my_device.get_users()
rprint(results)
my_device.close()
from napalm import get_network_driver
from rich import print as rprint

juniper_device = get_network_driver("junos")

with juniper_device(hostname="192.168.83.131", username="noorur", password="Juniper123") as device:
    results = device.get_config()
rprint(results["running"])
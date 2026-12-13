from napalm import get_network_driver
from rich import print as rprint

juniper_device = get_network_driver("junos")

with juniper_device(hostname="192.168.83.131", username="noorur", password="Juniper123") as device:
    device.load_replace_candidate(filename="R1.cfg")
    commit_result = device.commit_config()
rprint(commit_result)
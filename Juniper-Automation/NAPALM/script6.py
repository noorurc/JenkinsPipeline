from napalm import get_network_driver
from rich import print as rprint
import yaml

juniper_device = get_network_driver("junos")

with juniper_device(hostname="192.168.83.131", username="noorur", password="Juniper123") as device:
    device.load_merge_candidate(filename="R1.cfg")
    result = device.get_facts()
    yaml_result = yaml.safe_dump(result)
    rprint(yaml_result)
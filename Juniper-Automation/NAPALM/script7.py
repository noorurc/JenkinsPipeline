from napalm import get_network_driver
from rich import print as rprint
import yaml

juniper_device = get_network_driver("junos")

with juniper_device(hostname="192.168.83.131", username="noorur", password="Juniper123") as device:
    results = device.compliance_report("R1-validate.yaml")
if results['get_facts']['complies'] == True:
    rprint("R1 is compliant")
else:
    rprint("R1 is NOT compliant")
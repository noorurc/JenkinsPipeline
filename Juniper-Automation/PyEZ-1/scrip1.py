from jnpr.junos import Device
from jnpr.junos.exception import ConnectError
from rich import print as rprint
import getpass
import sys

device = Device(host="192.168.83.131", user="noorur", passwd="Juniper123")
try:
    device.open()
except ConnectError as err:
    print("Connection to device failed")
    sys.exit(1)
except Exception as err:
    print(err)
    sys.exit(1)

response = device.facts
rprint(f"{response["hostname"]} has serial number {response["serialnumber"]}")
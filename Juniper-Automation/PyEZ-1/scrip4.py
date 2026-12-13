from jnpr.junos import Device
from jnpr.junos.exception import ConnectError
from rich import print as rprint
import sys
from lxml import etree
import xmltodict

device = Device(host="192.168.83.131", user="noorur", passwd="Juniper123")
try:
    device.open()
except ConnectError as err:
    print("Connection to device failed")
    sys.exit(1)
except Exception as err:
    print(err)
    sys.exit(1)

response = device.rpc.get_ospf_neighbor_information()
neighbor = response.find(".//neighbor-id").text
neighbor_address = response.find(".//neighbor-address").text
rprint(f"neighbor with router-id {neighbor} has IP Address {neighbor_address}")
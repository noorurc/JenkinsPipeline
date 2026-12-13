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
dict_result = xmltodict.parse(etree.tostring(response).decode())
neighbor = dict_result["ospf-neighbor-information"]["ospf-neighbor"]

for address in neighbor:
    rprint(address)
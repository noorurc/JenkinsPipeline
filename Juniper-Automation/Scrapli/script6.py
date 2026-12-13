from netmiko import ConnectHandler
from my_devices import INVENTORY

myListOfConfig = ["set system host-name NETMIKO-LOOP", "set snmp community NETMIKO-LOOP", "commit"]

for device in INVENTORY:
    conn = ConnectHandler(device_type= "juniper",
        host= device["host"],
        username= device["user"],
        password= device["password"],)
    result = conn.send_config_set(config_commands=myListOfConfig)
    print(result)
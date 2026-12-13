from scrapli import Scrapli
from my_devices import INVENTORY

for device in INVENTORY:
    conn = Scrapli(
        host = device['host'],
        auth_username = device['user'],
        auth_password = device['password'],
        auth_strict_key = False,
        platform = "juniper_junos",
        )
    myConfigs = ["set system host-name R1-SCRAPLI-LOOP", "set snmp community SCRAPLI-LOOP", "commit"]
    conn.open()
    result = conn.send_configs(myConfigs)
    print(result.result)
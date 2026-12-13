from scrapli import Scrapli

my_device = {
    "host": "192.168.83.131",
    "auth_username": "noorur",
    "auth_password": "Juniper123",
    "auth_strict_key": False,
    "platform": "juniper_junos",
    }

conn = Scrapli(**my_device)
conn.open()
myConfigs = ["set system host-name R1-SCRAPLI", "set snmp community SCRAPLI", "commit"]
result = conn.send_configs(myConfigs)
print(result.result)
conn.close()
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
myCommands = ["show configuration | display set", "show interfaces terse"]
result = conn.send_commands(commands=myCommands)
print(result.result)
conn.close()
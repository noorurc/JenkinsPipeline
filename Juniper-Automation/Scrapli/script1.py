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
result = conn.send_command(command="show configuration | display set")
print(result.result)
conn.close()
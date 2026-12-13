from ncclient import manager

def connect():
    conn = manager.connect(
        host ="192.168.83.131",
        port=830,
        username="noorur",
        password="Juniper123",
        timeout=30,
        device_params={"name":"junos"},
        hostkey_verify=False,
    )
    response = conn.get_config("candidate")
    print(response)

connect()
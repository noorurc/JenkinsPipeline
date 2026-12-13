import sys
from jnpr.junos import Device
from jnpr.junos.utils.config import Config
from jnpr.junos.exception import ConnectError


device = Device(host="192.168.83.131", user="noorur", passwd="Juniper123")
try:
    device.open()
except ConnectError as err:
    print("Device connection failed")
    sys.exit(1)
except Exception as err:
    print(err)
    sys.exit(1)

config = Config(device)
protocols_config = """
protocols {
    ospf {
        area 0.0.0.0 {
            interface ge-0/0/0.0;
            interface ge-0/0/1.0;
            interface lo0.0;
        }
    }
    bgp {
        group iBGP {
            type internal;
            local-address 1.1.1.1;
            family l2vpn {
                signaling;
            }
            neighbor 3.3.3.3;
            neighbor 7.7.7.7;
        }
    }
    ldp {
        transport-address 1.1.1.1;
        interface ge-0/0/0.0;
        interface ge-0/0/1.0;
        interface lo0.0;
        session-protection;
    }
    mpls {
        interface ge-0/0/0.0;
        interface ge-0/0/1.0;
        interface lo0.0;
    }
}
"""
config.load(protocols_config)
config.pdiff()
if config.commit_check() == True:
    config.commit()
else:
    config.rollback()
device.close()
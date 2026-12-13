from genie.testbed import load
from rich import print as rprint

testbed = load("testbed.yaml")

for device in testbed.devices.keys():
    R = testbed.devices[device]
    R.connect(log_stdout=False)
    interfaces_terse = R.parse("show interfaces terse")
    rprint(interfaces_terse)
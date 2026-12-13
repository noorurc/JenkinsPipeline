from genie.testbed import load
from pyats.async_ import pcall
from rich import print as rprint

def get_interface_test(dev):
    interface_result = dev.parse("show interfaces terse")
    rprint(interface_result)

testbed = load("testbed.yaml")
testbed.connect(log_stdout=False)
results = pcall(get_interface_test, dev=testbed.devices.values())
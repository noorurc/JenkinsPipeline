from genie.testbed import load
from rich import print as rprint

testbed = load("testbed.yaml")

R1 = testbed.devices['R1']

R1.connect()

interface_terse = R1.parse("show interfaces terse")

rprint(interface_terse)
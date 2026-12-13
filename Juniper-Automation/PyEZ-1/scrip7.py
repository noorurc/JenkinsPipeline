from nornir import InitNornir
from nornir_utils.plugins.functions import print_result
from nornir_pyez.plugins.tasks import pyez_config, pyez_commit

nr = InitNornir(config_file="config.yaml")
snmp_config = """
snmp {
    community R1-COM1;
    community R1-COM2;
    community UNDEFINED;
    community NETMIKO;
    community Nornir;
    community 111111;
}
"""
def test_stuff(task):
    task.run(task=pyez_config, payload=snmp_config)
    task.run(task=pyez_commit)

results = nr.run(task=test_stuff)
print_result(results)
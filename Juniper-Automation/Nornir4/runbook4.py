from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko.tasks import netmiko_send_config
from nornir.core.filter import F

nr = InitNornir(config_file="config.yaml")

def test_some_config(task):
    task.run(task=netmiko_send_config, config_commands=["set snmp community MANCHESTER-BLAHBLAH"])

north_devices = nr.filter(F(location="north") & F(city="manchester"))
results = north_devices.run(task=test_some_config)
print_result(results)
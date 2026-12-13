from nornir import InitNornir
import logging
import os
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko.tasks import netmiko_send_config

logger = logging.getLogger(__name__)
nr = InitNornir(config_file="config.yaml")

def push_snmp(task, filename):
    if not os.path.isfile(filename):
        logger.error(f("{filename} cannot be found"))
        return
    task.run(task=netmiko_send_config, config_file=filename)


manchester = nr.filter(location="north", city="manchester")
results = manchester.run(task=push_snmp, filename="northconfig.cfg")
print_result(results)
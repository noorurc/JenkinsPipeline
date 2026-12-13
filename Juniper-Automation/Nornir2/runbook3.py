from nornir import InitNornir
from nornir_netmiko.tasks import netmiko_send_command
from nornir_utils.plugins.functions import print_result
import json
from nornir.core.task import Result
import logging

nr = InitNornir(config_file="config.yaml")

def new_random_test(task):
    interfaces = task.run(task=netmiko_send_command, severity_level=logging.DEBUG,
                             command_string="show configuration interfaces | display json")
    int_terse = interfaces.result
    interface_json = json.loads(int_terse)
    interface = interface_json["configuration"]["interfaces"]["interface"]
    result_list = []
    
    for intf in interface:
        int_name = intf["name"]
        unit = intf["unit"]
        for element in unit:
            addresses = element["family"]["inet"]["address"]
            for name in addresses:
                ip = name["name"]
        result_list.append(f"{int_name} has IP Address of {ip}")
    return Result(host=task.host, result=result_list)

result = nr.run(task=new_random_test)

print_result(result)
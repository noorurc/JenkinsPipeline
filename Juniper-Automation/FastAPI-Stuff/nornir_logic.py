from nornir_netmiko.tasks import netmiko_send_command
from nornir import InitNornir

nr = InitNornir(config_file="config.yaml")

def get_all_configs():
    result = nr.run(task=netmiko_send_command, command_string="show configuration")
    return result

def get_all_interfaces():
    result = nr.run(task=netmiko_send_command, command_string="show configuration interfaces")
    return result
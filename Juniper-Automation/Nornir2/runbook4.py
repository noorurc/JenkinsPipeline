from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get
from nornir_utils.plugins.functions import print_result
import json

nr = InitNornir(config_file="config.yaml")

def pull_some_data(task):
    task.run(task=napalm_get, getters=[])

result = nr.run(task=new_random_test)

print_result(result)
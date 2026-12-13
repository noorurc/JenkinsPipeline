from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result

nr = InitNornir(config_file="config.yaml")

def print_stuff(task):
    return Result(host=task.host, result=task.host["location"])

results = nr.run(task=print_stuff)
print_result(results)
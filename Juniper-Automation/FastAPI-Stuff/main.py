from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from yaml import safe_load
from nornir_logic import get_all_configs
from nornir_logic import get_all_interfaces
from rich import print as rprint
from nornir_netmiko.tasks import netmiko_send_command
from nornir import InitNornir

nr = InitNornir(config_file="config.yaml")

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
def root():
    return "hello world"


@app.get("/all", tags=["variables"])
def get_all_vars() -> dict:
    """ Get all host information for the Nornir host.yaml file
    Returns:
        dict: Dictionary of the variables
    """
    with open("group_vars/all.yaml", encoding="utf-8") as file:
        all_vars = safe_load(file)
    return {"all": all_vars}

@app.get("/devinfo")
def get_all_info():
    with open("hosts.yaml", encoding="utf-8") as file:
        info_data = safe_load(file)
    return {"info": info_data}

@app.get("/configurations")
async def get_running():
    result = get_all_configs()
    return result

@app.get("/interfaces")
async def get_interfaces():
    result = get_all_interfaces()
    return result

@app.get("/get-running/{hostname}")
async def get_running_device(hostname):
    device = nr.filter(device_name=f"{hostname}")
    return device.run(netmiko_send_command, command_string="show configuration")

@app.get("/interfaces/{hostname}")
async def get_running_device(hostname):
    device = nr.filter(device_name=f"{hostname}")
    return device.run(netmiko_send_command, command_string="show configuration interfaces")
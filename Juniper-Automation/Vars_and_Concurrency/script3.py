from inventory import DEVICES
from utils import load_vars, configure_junos, generate_config
from concurrent.futures import ThreadPoolExecutor

def main(device):
        groups = device["groups"]
        hostname = device["hostname"]
        device_vars = load_vars(device, groups)
        configuration = generate_config(device_vars)
        configure_junos(hostname, configuration)

with ThreadPoolExecutor() as executor:
        results = executor.map(main, DEVICES)
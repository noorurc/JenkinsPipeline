from netmiko import ConnectHandler
from rich import print as rprint
import xmltodict
from collections import defaultdict
import ipaddress

from inv import DEVICES

def gather_ospf(host, username, password):
    with ConnectHandler(
        device_type="juniper_junos",
        host=host,
        username=username,
        password=password,
        port=22,
    ) as conn:
        ospf_xml = conn.send_command(command_string="show ospf interface detail | display xml")
        return xmltodict.parse(ospf_xml)["rpc-reply"]["ospf-interface-information"]["ospf-interface"] 

def parse_ospf(config_dict, hostname, ospf_xml):
    for interface in ospf_xml:
        interface_name = interface["interface-name"][:-2]
        interface_address = interface["interface-address"]
        interface_mask = interface["address-mask"]
        interface_area = interface["ospf-area"]
        interface_mtu = interface["mtu"]
        interface_hello = interface["hello-interval"]
        interface_dead = interface["dead-interval"]
        interface_stub = interface["ospf-stub-type"]
        interface_auth = interface["authentication-type"]
        subnet = str(ipaddress.IPv4Network(f"{interface_address}/{interface_mask}", strict=False))
        config_dict[hostname][interface_name] = [
            interface_area,
            subnet,
            interface_mtu,
            interface_hello,
            interface_dead,
            interface_stub,
            interface_auth,
        ]
     #  rprint(f"{hostname} has OSPF configured on {interface_name}")
     #  rprint(f"{interface_name} has IP Address, which is a part of the {subnet} in {hostname}")
   # rprint(config_dict)

def find_juniper_lldp(config_dict, warning_list, hostname, host, username, password):
    with ConnectHandler(
        device_type="juniper_junos",
        host=host,
        username=username,
        password=password,
        port=22,
    ) as conn:
        result = conn.send_command(command_string="show lldp neighbors | display xml")
        structured_interfaces = xmltodict.parse(result)
        for interface in structured_interfaces["rpc-reply"][
            "lldp-neighbors-information"
        ]["lldp-neighbor-information"]:
            remote_hostname = interface["lldp-remote-system-name"]
            local_interface = interface["lldp-local-port-id"]
            remote_interface = interface["lldp-remote-port-id"]

            compare_ospf(
                config_dict=config_dict,
                warning_list=warning_list,
                hostname=hostname,
                local_interface=local_interface,
                remote_hostname=remote_hostname,
                remote_interface=remote_interface,
            )


def compare_ospf(config_dict, warning_list, hostname, local_interface, remote_hostname, remote_interface):
    (
        local_area_id,
        local_ospf_net,
        local_mtu,
        local_hello,
        local_dead,
        local_stub,
        local_auth,
    ) = config_dict[hostname][local_interface]

    (
        remote_area_id,
        remote_ospf_net,
        remote_mtu,
        remote_hello,
        remote_dead,
        remote_stub,
        remote_auth,
    ) = config_dict[remote_hostname][remote_interface]

    for local_var, remote_var, description in zip(
        [
            local_area_id,
            local_ospf_net,
            local_mtu,
            local_hello,
            local_dead,
            local_stub,
            local_auth,
        ],
        [
            remote_area_id,
            remote_ospf_net,
            remote_mtu,
            remote_hello,
            remote_dead,
            remote_stub,
            remote_auth,
        ],
        ["Area", "Network", "MTU", "Hello", "Dead", "Stub", "Auth"],
    ):
        if local_var != remote_var:
            warning_list.append(
                f"{local_interface} {hostname} {description} {local_var} != {remote_interface} {remote_hostname} {description} {remote_var}"
            )

    
def get_rids(host, username, password, rid_list):
    with ConnectHandler(
            device_type="juniper_junos",
            host=host,
            username=username,
            password=password,
            port=22,
        ) as conn:
            overview_xml = conn.send_command(command_string="show ospf overview | display xml")
            overview_dict = xmltodict.parse(overview_xml)['rpc-reply']['ospf-overview-information']['ospf-overview']
            rid_list.append(overview_dict["ospf-router-id"])

def main():
    config_dict = defaultdict(dict)
    warning_list = []
    rid_list =[]
    duplicate_list = []
    data = {}
    for device in DEVICES:
        hostname = device["hostname"]
        host = device["host"]
        username = device["username"]
        password = device["password"]
        ospf_xml = gather_ospf(host=host, username=username, password=password)
        parse_ospf(config_dict=config_dict, hostname=hostname, ospf_xml=ospf_xml)

    for device in DEVICES:
        hostname = device["hostname"]
        host = device["host"]
        username = device["username"]
        password = device["password"]
        find_juniper_lldp(config_dict=config_dict, warning_list=warning_list, 
                          hostname=hostname, host=host, username=username, password=password)
        get_rids(host=host, username=username, password=password, rid_list=rid_list)


    for rid in rid_list:
        if rid_list.count(rid)>1:
            duplicate_list.append(rid)
            data = set(duplicate_list)
    if data:
        rprint(f"Warning: duplicate RIDs in the network: {duplicates}")

    if warning_list:
        for warning in warning_list:
            rprint(warning)
    else:
        rprint("everything is in working order")

main()
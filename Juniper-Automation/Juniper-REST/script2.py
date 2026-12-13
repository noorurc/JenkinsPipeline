import json
import requests
from rich import print as rprint

BASE_URL = "http://192.168.83.131:3000/rpc"

endpoint = "/get-ospf-interface-information"
credentials = ("noorur", "Juniper123")

headers = {"Accept": "application/json"}

try:
    response = requests.get(BASE_URL + endpoint, auth=credentials, headers=headers)
    dict_response = json.loads(response.text)
    rprint(dict_response)

except requests.exceptions.RequestException as err:
    rprint(f"ERROR: {err}")

except Exception as e:
    rprint(f"ERROR: {e}")
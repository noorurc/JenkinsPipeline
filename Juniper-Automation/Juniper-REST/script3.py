import json
import httpx
from rich import print as rprint

BASE_URL = "http://192.168.83.131:3000/rpc/"
endpoint = "get-ospf-neighbor-information"

credentials = ("noorur", "Juniper123")
headers = {"Accept": "application/json"}

try:
    with httpx.Client() as client:
        response = client.post(BASE_URL + endpoint, auth=credentials, headers=headers)
        response.raise_for_status()
        rprint(json.loads(response.text))

except httpx.HTTPError as h_err:
    print(f"HTTP ERROR: {h_err}")
except httpx.ConnectTimeout as t_err:
    print(f"TIMEOUT ERROR: {t_err}")
except Exception as e:
    print("ERROR: {e}")
import json
from rich import print as rprint

my_json_data = '{"name": "noorur", "location": "London", "age": "40"}'
my_dict = json.loads(my_json_data)
rprint(my_dict['name'])
import json,pathlib
print(json.loads(pathlib.Path(__file__).with_name("entries.json").read_text())["holiday"])

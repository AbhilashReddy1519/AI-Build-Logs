import json

data = {"role": "user", "content":"hi"}

text = json.dumps(data)   # dict -> JSON string
print(text, type(text))

back = json.loads(text)   # JSON string -> dict
print(back, type(back))

# JSON is not exactly Python: quotes are always double, true/false are lowercase
print(json.dumps({"ok": True, "value": None}))
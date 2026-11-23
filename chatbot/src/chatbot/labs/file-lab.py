import json
from pathlib import Path

currentdir = Path(__file__).resolve().parent

folder = currentdir.joinpath(Path("tmp_data"))
print(folder)

folder.mkdir(parents=True, exist_ok=True)

messages = [
  {"role": "user", "content": "hi"},
  {"role": "assistant", "content": "hello!"}
]

path = folder / "chat.json"
path.write_text(json.dumps(messages, indent=2), encoding="utf-8")
print("Wrote: ", path)

loaded = json.loads(path.read_text(encoding="utf-8"))
print(loaded == messages)

log = folder / "log.jsonl"

for m in messages:
  with log.open("a", encoding='utf-8') as f:
    f.write(json.dumps(m) + "\n")

for line in log.read_text(encoding='utf-8').splitlines():
  print(json.loads(line))


try:
  json.loads("{'role':'user'}")
except json.JSONDecodeError as e:
  print("Bad JSON: ", e)

try:
  Path("does_not_exist.json").read_text(encoding='utf-8')
except FileNotFoundError as e:
  print("missing file: ", e)

  
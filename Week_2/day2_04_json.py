"""Day 2 - JSON: dump/load for files, dumps/loads for strings."""
import json
import os
from pathlib import Path

# Keep every practice file in a "sample_output" folder next to this script
OUTPUT = Path(__file__).resolve().parent / "sample_output"
OUTPUT.mkdir(exist_ok=True)
os.chdir(OUTPUT)

branch = {"name": "ललितपुर", "items": ["momo", "tea"], "rating": 4.6}
p = Path("branch.json")

# indent makes it readable; ensure_ascii=False keeps Nepali readable
with open(p, "w", encoding="utf-8") as f:
    json.dump(branch, f, indent=2, ensure_ascii=False)

with open(p, encoding="utf-8") as f:
    back = json.load(f)
print(back["name"], back == branch)

# String versions, e.g. for an API response
text = '{"open": true, "manager": null}'
data = json.loads(text)          # true -> True, null -> None
print(data)
print(json.dumps(data))

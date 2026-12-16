"""Day 1 - Writing and reading files.

Modes: "r" read | "w" wipe and write | "a" append | "x" create only
"with" closes the file automatically, even if an error happens.
"""
import os
from pathlib import Path

# Keep every practice file in a "sample_output" folder next to this script
OUTPUT = Path(__file__).resolve().parent / "sample_output"
print(OUTPUT)
OUTPUT.mkdir(exist_ok=True)
os.chdir(OUTPUT)

# Manual style: close() is skipped if an error happens before it
f = open("notes.txt", "w", encoding="utf-8")
f.write("Rs 12,600\n")
f.close()

# Preferred style: "with" always closes the file
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Today's sales: Rs 12,500\n")

# Warning: opening in "w" mode erases the old content immediately

# write() does not add a new line, so add "\n" yourself
lines = ["Sun 3600", "Mon 4200", "Tue 3900"]
with open("daily_sales.txt", "w", encoding="utf-8") as f:
    f.write("Daily sales\n")
    for line in lines:
        f.write(line + "\n")

# Ways to read: read(), readline(), readlines(), or loop over the file
with open("daily_sales.txt", encoding="utf-8") as f:
    header = f.readline().strip()      # first line only
    for line in f:                     # remaining lines, one at a time
        day, amount = line.split()
        print(day, int(amount) * 2)

# Nepali text: always state the encoding
with open("greet.txt", "w", encoding="utf-8") as f:
    f.write("नमस्ते, Kathmandu!\n")
with open("greet.txt", encoding="utf-8") as f:
    print(f.read().strip())

# Read numbers from a file, skipping blank lines
with open("amounts.txt", "w", encoding="utf-8") as f:
    f.write("3600\n5200\n2700\n\n3500\n")
with open("amounts.txt", encoding="utf-8") as f:
    amounts = [float(line) for line in f if line.strip()]
print(len(amounts), sum(amounts), max(amounts))

# Where is Python looking for relative paths?
print(os.getcwd())

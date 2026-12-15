"""Missing file and bad row (slides 38-40)

Change filename to "data/missing.csv" and run again.
Never use a bare except: name the error you expect.
"""

# ---- Setup (data/functions from an earlier example) ----
import os
from pathlib import Path
# Work from this script's folder (run 14_create_csv.py first if data/ is missing)
os.chdir(Path(__file__).resolve().parent)   # so data/ is found from any folder

print('\n--- Case 1: missing file ---')
# csv is the built-in module for reading CSV files
import csv

filename = "data/sales.csv"        # change to "data/missing.csv" and rerun
# Start with an empty list, so the next part works even if reading fails
rows = []
# Try to open and read the file
try:
    # 'with' closes the file automatically when the block ends
    with open(filename, newline="", encoding="utf-8") as f:   # closes itself
        # Each line of the file becomes a list of text values
        rows = list(csv.reader(f))
    print("Read", len(rows), "rows")       # includes the header
# Runs only if the file does not exist
except FileNotFoundError:
    print(f"Could not find '{filename}'. Check the name and folder.")

print('\n--- Case 2: bad row ---')
# One counter for money, one for rows we could not read
total, bad = 0, 0
# rows[1:] means every row except the first
for row in rows[1:]:                 # skip the header
    try:
        # float() fails on text such as N/A
        total += float(row[2])       # amount column
    except ValueError:
        bad += 1
        print("Skipping bad row:", row)
# Report the result and what was skipped
print("Total sales:", total, "| bad rows:", bad)   # always report what you skipped

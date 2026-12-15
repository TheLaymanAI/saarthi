"""Mini program: safe sales reader (slide 41)
"""

# ---- Setup (data/functions from an earlier example) ----
import os
from pathlib import Path
# Work from this script's folder so data/sales.csv is found
os.chdir(Path(__file__).resolve().parent)   # so data/ is found from any folder
import csv

# Function 1: read the file and return its rows
def read_rows(filename):
    try:
        with open(filename, newline="", encoding="utf-8") as f:
            # Return all rows except the header
            return list(csv.reader(f))[1:]
    # If the file is missing, say so and return an empty list
    except FileNotFoundError:
        print(f"Missing file: {filename}")
        return []                       # the rest of the program still works

# Function 2: add up the amount column
def total_amount(rows):
    total, bad = 0, 0
    # Look at one row at a time
    for r in rows:
        try:
            # Column 2 is the amount
            total += float(r[2])
        # Count the bad row and carry on
        except ValueError:
            bad += 1
    # Send back both results
    return total, bad

# Read the file, then pass the rows straight into the total function
t, bad = total_amount(read_rows("data/sales.csv"))
print(f"Total Rs {t:,.0f} ({bad} bad rows)")

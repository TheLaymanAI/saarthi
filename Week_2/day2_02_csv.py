"""Day 2 - The csv module: reader, DictReader and DictWriter.

Always open CSV files with newline="" to avoid blank rows on Windows.
"""
import csv
import os
from pathlib import Path

# Keep every practice file in a "sample_output" folder next to this script
OUTPUT = Path(__file__).resolve().parent / "sample_output"
OUTPUT.mkdir(exist_ok=True)
os.chdir(OUTPUT)


def to_float(text):
    """Return a float, or None for blank or invalid text."""
    try:
        return float(text.replace(",", "").strip())
    except (ValueError, AttributeError):   # AttributeError covers None
        return None


# Create sample files
Path("data").mkdir(exist_ok=True)
Path("customers.csv").write_text(
    'name,address,amount\nSita,"Baneshwor, Kathmandu",1200\nRam,Pokhara,850\n',
    encoding="utf-8")
Path("data/sales.csv").write_text(
    "date,branch,amount\n"
    "2083-08-01,Baneshwor,3600\n"
    "2083-08-01,Lalitpur,5200\n"
    "2083-08-02,Baneshwor,4800\n"
    "2083-08-02,Lalitpur,2900\n"
    "2083-08-03,Baneshwor,4100\n",
    encoding="utf-8")

# Why split(",") fails: the comma inside quotes also gets split
line = 'Sita,"Baneshwor, Kathmandu",1200'
print(line.split(","))

# csv.reader gives each row as a list
with open("customers.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)          # take off the header row
    rows = list(reader)
print(header)
print(rows[0])

# DictReader gives each row as a dictionary; all values are text
with open("data/sales.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(len(rows), rows[0]["branch"], rows[0]["amount"])

# Convert before calculating
print([to_float(x) for x in ["3600", " 1,200 ", "N/A", "", None]])
amounts = [to_float(r["amount"]) for r in rows]
good = [a for a in amounts if a is not None]
baneshwor = sum(to_float(r["amount"]) or 0
                for r in rows if r["branch"] == "Baneshwor")   # like SUMIF
print(len(good), sum(good), baneshwor)

# Semicolon files need delimiter=";"
Path("semi.csv").write_text("date;branch;amount\n2083-08-01;Baneshwor;3600\n",
                            encoding="utf-8")
with open("semi.csv", newline="", encoding="utf-8") as f:
    print(list(csv.DictReader(f, delimiter=";")))

# Excel adds an invisible mark (BOM) at the start; utf-8-sig removes it
Path("excel.csv").write_text("date,amount\n2083-08-01,3600\n", encoding="utf-8-sig")
with open("excel.csv", newline="", encoding="utf-8-sig") as f:
    print(list(csv.DictReader(f))[0]["date"])

# DictWriter: list of dictionaries -> CSV file
summary = [
    {"branch": "Baneshwor", "total": 12500, "rows": 3},
    {"branch": "Lalitpur", "total": 8100, "rows": 2},
]
out = Path("reports") / "branch_summary.csv"
out.parent.mkdir(parents=True, exist_ok=True)
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["branch", "total", "rows"])  # column order
    w.writeheader()
    w.writerows(summary)
print(out.read_text(encoding="utf-8"))

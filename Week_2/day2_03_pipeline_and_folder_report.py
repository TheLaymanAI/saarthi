"""Day 2 - Cleaning pipeline and folder report: raw CSV in, clean CSV out."""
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
    except (ValueError, AttributeError):
        return None


def clean(row):
    """Tidy the branch name and convert the amount."""
    return {"branch": row["branch"].strip().title(),
            "amount": to_float(row["amount"])}


# Use a separate folder so other scripts' files are not mixed in
data = Path("pipeline_data")
data.mkdir(exist_ok=True)
(data / "raw.csv").write_text(
    "branch,amount\n baneshwor ,3600\nLALITPUR,N/A\nlalitpur,5200\n",
    encoding="utf-8")

# The raw file is only read, never overwritten
with open(data / "raw.csv", newline="", encoding="utf-8-sig") as f:
    raw = list(csv.DictReader(f))
clean_rows = [c for c in (clean(r) for r in raw) if c["amount"] is not None]
print(f"in {len(raw)} · out {len(clean_rows)} · dropped {len(raw) - len(clean_rows)}")

Path("reports").mkdir(exist_ok=True)
with open("reports/clean.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["branch", "amount"])
    w.writeheader()
    w.writerows(clean_rows)

# Folder report: one summary line for every CSV in the folder
summary = []
for path in sorted(data.glob("*.csv")):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    amounts = [to_float(r.get("amount")) for r in rows]   # get() avoids KeyError
    summary.append({"file": path.name, "rows": len(rows),
                    "total": sum(a for a in amounts if a is not None)})

with open("reports/summary.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["file", "rows", "total"])
    w.writeheader()
    w.writerows(summary)
print(summary)

"""Day 2 - load_sales(): a safe loader, tested with deliberately bad files."""
import csv
import os
from pathlib import Path

# Keep every practice file in a "sample_output" folder next to this script
OUTPUT = Path(__file__).resolve().parent / "sample_output"
OUTPUT.mkdir(exist_ok=True)
os.chdir(OUTPUT)

REQUIRED = {"date", "branch", "amount"}


def to_float(text):
    """Return a float, or None for blank or invalid text."""
    try:
        return float(text.replace(",", "").strip())
    except (ValueError, AttributeError):
        return None


def check_columns(rows, path):
    """Reject a file that is empty or has missing columns."""
    if not rows:
        raise ValueError(f"{path.name}: file has no data rows")
    missing = REQUIRED - set(rows[0].keys())     # set difference
    if missing:
        raise KeyError(f"{path.name}: missing column(s) {sorted(missing)}")


def load_sales(path):
    """Return (good_rows, bad_row_numbers)."""
    path = Path(path)
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    check_columns(rows, path)
    good, bad = [], []
    for i, r in enumerate(rows, start=2):        # row 1 is the header
        amount = to_float(r["amount"])
        if amount is None:
            bad.append(i)
        else:
            good.append({**r, "amount": amount})  # copy row, replace amount
    return good, bad


# "Break the loader" lab: make one good file and several bad ones
folder = Path("loader_tests")
folder.mkdir(exist_ok=True)
head = "date,branch,amount\n"
tests = {
    "good.csv": head + "2083-08-01,Baneshwor,3600\n",
    "malformed.csv": head + "2083-08-01,Lalitpur,12OO\n2083-08-02,Lalitpur,N/A\n",
    "missing_column.csv": "date,branch\n2083-08-01,Baneshwor\n",
    "empty.csv": head,
}
for name, text in tests.items():
    (folder / name).write_text(text, encoding="utf-8")

# The last name does not exist, to show FileNotFoundError
for name in [*tests, "not_here.csv"]:
    path = folder / name
    try:                                          # only the risky line
        good, bad = load_sales(path)
    except FileNotFoundError:
        print(f"No file at {path.resolve()}")
    except (KeyError, ValueError) as e:
        print(f"Problem: {e}")
    else:
        print(f"{name}: {len(good)} good, {len(bad)} bad rows {bad}")

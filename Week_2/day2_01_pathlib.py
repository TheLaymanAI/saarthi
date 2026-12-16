"""Day 2 - pathlib: paths that work on Windows, Mac and Linux."""
import os
from pathlib import Path

# Keep every practice file in a "sample_output" folder next to this script
OUTPUT = Path(__file__).resolve().parent / "sample_output"
OUTPUT.mkdir(exist_ok=True)
os.chdir(OUTPUT)

# The "/" operator joins path parts
p = Path("data") / "bhadra_sales.csv"
print(p, p.name, p.stem, p.suffix, p.parent)

# Create a data folder and some sample files to work with
data = Path("data")
data.mkdir(exist_ok=True)
for name in ["ashwin_sales.csv", "bhadra_sales.csv", "kartik_sales.csv"]:
    (data / name).write_text("date,branch,amount\n", encoding="utf-8")

# Check before reading or writing
print(p.exists(), p.is_file(), p.parent.is_dir())

# parents=True makes missing parents; exist_ok=True avoids an error on reruns
out_dir = Path("reports/2083-mangsir")
out_dir.mkdir(parents=True, exist_ok=True)
print(out_dir.is_dir())

# glob finds files by pattern; rglob also searches sub-folders
for f in sorted(data.glob("*.csv")):
    print(f.name, f.stat().st_size, "bytes")
print(list(data.rglob("*.csv")))

# One-line write and read for small text files
note = Path("reports/summary.txt")
note.write_text("Bhadra total: Rs 4,52,300\n", encoding="utf-8")
print(note.read_text(encoding="utf-8").strip())

Path("data/branches.txt").write_text("Baneshwor\nLalitpur\n", encoding="utf-8")
print(Path("data/branches.txt").read_text(encoding="utf-8").splitlines())

# Building paths from the script's own location (for a project layout like src/report.py):
#   ROOT = Path(__file__).resolve().parent.parent
# In a notebook there is no __file__, so use:
#   ROOT = Path.cwd().parent

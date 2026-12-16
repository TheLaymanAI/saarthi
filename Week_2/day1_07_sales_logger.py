"""Day 1 - Run log (append mode) and the sales logger lab."""
from datetime import datetime
import os
from pathlib import Path

# Keep every practice file in a "sample_output" folder next to this script
OUTPUT = Path(__file__).resolve().parent / "sample_output"
OUTPUT.mkdir(exist_ok=True)
os.chdir(OUTPUT)


def log(message):
    """Add a time-stamped line; "a" keeps the earlier history."""
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open("run_log.txt", "a", encoding="utf-8") as f:
        f.write(f"{stamp}  {message}\n")


def save_day(day, amount, path="week.txt"):
    """Append one line such as 'Sun,3600'."""
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{day},{amount}\n")


def load_week(path="week.txt"):
    """Read the file back as a list of (day, int) tuples."""
    with open(path, encoding="utf-8") as f:
        return [(d, int(a)) for d, a in
                (line.strip().split(",") for line in f if line.strip())]


log("Loaded 1,240 rows")
log("Dropped 12 bad rows")

days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
sales = [3600, 4200, 3900, 5100, 6400, 7200, 2800]

# Start fresh so running twice does not double every line
Path("week.txt").unlink(missing_ok=True)
for d, s in zip(days, sales):
    save_day(d, s)

week = load_week()
# Best day, then total ("_" means we ignore the day name)
print(max(week, key=lambda p: p[1]), sum(a for _, a in week))   # ('Fri', 7200) 33200

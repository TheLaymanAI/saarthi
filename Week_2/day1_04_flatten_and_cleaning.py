"""Day 1 - Flattening, pulling a column, a cleaning pipeline and drills."""

# Flatten a list of lists: outer loop first, inner loop second
week_by_branch = [[3600, 4200], [5200, 2900], [4100]]
all_sales = [s for branch in week_by_branch for s in branch]
print(all_sales, sum(all_sales))

# A list of dictionaries is a table; a comprehension pulls out a column
sales = [
    {"branch": "Baneshwor", "item": "Tea", "amount": 3600},
    {"branch": "Lalitpur", "item": "Momo", "amount": 5200},
    {"branch": "Baneshwor", "item": "Momo", "amount": 4800},
]
amounts = [r["amount"] for r in sales]                          # one column
baneshwor = [r for r in sales if r["branch"] == "Baneshwor"]    # filtered rows
print(amounts, len(baneshwor))

# Three-step cleaning pipeline
raw = [" ram, 1200", "SITA,  850", "", "hari,abc", "Gita, 400 "]
rows = [r for r in raw if r.strip()]                            # 1. drop blanks
pairs = [r.split(",") for r in rows]                            # 2. split
clean = [(n.strip().title(), a.strip()) for n, a in pairs]
valid = [(n, int(a)) for n, a in clean if a.isdigit()]          # 3. keep numbers
print(valid)
print("dropped:", len(raw) - len(valid))                        # always report this

# Drill answers
squares = [n * n for n in range(1, 11)]
names = ["ram", "", "sita"]
upper = [n.upper() for n in names if n]
prices = [300, 650, 900, 120]
discounted = [p * 0.9 for p in prices if p > 500]               # 10% off above 500
items = ["tea", "momo", "lassi"]
lengths = {i: len(i) for i in items}                            # item -> name length
print(squares, upper, discounted, lengths, sep="\n")

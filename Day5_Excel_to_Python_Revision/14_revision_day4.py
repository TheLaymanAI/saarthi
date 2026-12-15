"""Day 4 in one cell (slides 31-33)
"""

# Day 4 in one cell
# A function with a one-line if/else
def band(x):
    return "High" if x >= 5000 else "Normal"

# Dictionary and set
prices = {"tea": 30, "momo": 180}
seen = set(["tea", "tea", "momo"])
# Try to convert text that is not a clean number
try:
    qty = int("3 plates")
# The conversion fails, so use 0 instead
except ValueError:
    qty = 0
# Missing key 'lassi' gives the default 0; the set has no duplicates
print(band(5200), prices.get("lassi", 0), len(seen), qty)

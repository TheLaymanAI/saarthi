"""Day 1 - lambda, sorted(key=...), max() and min()."""


def add_vat(p):
    """Add 13% VAT."""
    return p * 1.13


add_vat2 = lambda p: p * 1.13     # same thing as a one-expression function
print(add_vat(100), add_vat2(100))

sales = [
    {"branch": "Baneshwor", "amount": 3600},
    {"branch": "Lalitpur", "amount": 5200},
    {"branch": "Bhaktapur", "amount": 4800},
]
# key= says what to compare; reverse=True puts the largest first
top = sorted(sales, key=lambda r: r["amount"], reverse=True)
print([r["branch"] for r in top[:2]])                      # top 2 branches
print(sorted(["momo", "Tea", "chowmein"], key=str.lower))  # ignore capitals

days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
amounts = [3600, 4200, 3900, 5100, 6400, 7200, 2800]
# max/min with key= return the whole (day, amount) pair
best = max(zip(days, amounts), key=lambda pair: pair[1])
worst = min(zip(days, amounts), key=lambda pair: pair[1])
print(best, worst)

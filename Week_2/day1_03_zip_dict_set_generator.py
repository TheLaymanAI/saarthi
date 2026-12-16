"""Day 1 - zip(), dict/set comprehensions, generators, any() and all()."""

# zip() pairs items by position and stops at the shorter list
days = ["Sun", "Mon", "Tue", "Wed"]
sales = [3600, 4200, 3900, 5100]
pairs = list(zip(days, sales))
print(pairs[0], len(pairs))

# Dict comprehension: {key: value for ...}
menu = {"tea": 30, "momo": 180, "lassi": 90}
menu_vat = {item: round(p * 1.13, 2) for item, p in menu.items()}
print(menu_vat)
by_day = {d: s for d, s in zip(days, sales)}
print(by_day["Mon"])

# Filter, flip and rename a dictionary
prices = {"sugar": 110, "rice": 95, "oil": 290, "ghee": 950}
expensive = {k: v for k, v in prices.items() if v > 200}
flipped = {v: k for k, v in prices.items()}      # safe only if values are unique
upper = {k.upper(): v for k, v in prices.items()}
print(expensive)
print(flipped[95], list(upper)[:2])

# Duplicate keys overwrite silently: the last value wins
orders = [("tea", 30), ("momo", 180), ("tea", 35)]
last_price = {item: p for item, p in orders}
print(last_price)

# Set comprehension: unique values. Clean first, then duplicates disappear.
rows = [" Kathmandu", "lalitpur", "KATHMANDU ", "Pokhara", "lalitpur"]
districts = {r.strip().title() for r in rows}
print(sorted(districts), len(districts))         # note: {} is a dict, set() is an empty set

# Generator expression: values are produced one at a time (saves memory)
amounts = [450, 1200, 300, 1200, 800]
total_big = sum(o for o in amounts if o >= 500)
most = max(o * 1.13 for o in amounts)
print(total_big, round(most))

# any() / all(): quick data validation
checks = [3600, 4200, -50, 3900]
print(any(a < 0 for a in checks))                # is any value negative?
print(all(a > 0 for a in checks))                # are all values positive?
records = [{"amount": 3600}, {"amount": None}]
print(all(r["amount"] is not None for r in records))

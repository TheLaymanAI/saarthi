"""Dictionaries and counting (slides 22-24)
"""

print('\n--- Basics ---')
# A dictionary stores key: value pairs (item: price)
prices = {"sugar": 110, "rice": 95, "oil": 290}
# Look up a price using the item name
print(prices["rice"])
prices["dal"] = 160                        # add
prices["sugar"] = 115                      # update
print(prices.get("ghee", "not sold"))      # safe lookup with a default
# Number of items in the dictionary
print(len(prices))

print('\n--- Looping ---')
# .items() gives each name with its price
for item, price in prices.items():
    # Print only items costing more than Rs 100
    if price > 100:
        print(f"{item}: Rs {price}")
# Check for a key, then list all keys and all values
print("rice" in prices, list(prices.keys()), list(prices.values()))
# del removes an item
del prices["oil"]
print(prices)

print('\n--- Counting ---')
# All orders of the day, with repeats
orders_today = ["momo", "tea", "momo", "chowmein", "tea", "momo", "lassi", "momo"]
# Empty dictionary to hold item: how many
counts = {}
for item in orders_today:
    # Take the current count (0 if new) and add 1
    counts[item] = counts.get(item, 0) + 1     # a pivot table in disguise
print(counts)

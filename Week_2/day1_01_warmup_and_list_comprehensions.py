"""Day 1 - Warm-up and list comprehensions.

A comprehension builds a new list from an iterable in one line:
    [expression for item in iterable if condition]
Python runs it loop first, then the filter, then the expression.
"""

# Warm-up: the Week 1 way (empty list + loop + if + append)
sales = [3600, 4200, 2800, 5100]
big = []
for s in sales:
    if s > 3500:                  # keep only sales above 3500
        big.append(s * 1.13)      # add 13% VAT
print(len(big), round(big[0]))    # 3 4068

# Loop version: VAT on prices above Rs 100
prices = [80, 150, 220, 95, 400]
with_vat = []
for p in prices:
    if p > 100:
        with_vat.append(round(p * 1.13, 2))
print(with_vat)

# Comprehension version: same result in one expression
with_vat = [round(p * 1.13, 2) for p in prices if p > 100]
print(with_vat)                   # [169.5, 248.6, 452.0]

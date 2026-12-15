"""Pivot tables (slides 13-14)
"""

# ---- Setup (data/functions from an earlier example) ----
# Our "sheet": a list of rows, and each row is a dictionary (column name -> value)
sales = [
    {"date": "2081-06-01", "branch": "Baneshwor", "product": "Tea",  "amount": 3600},
    {"date": "2081-06-01", "branch": "Lalitpur",  "product": "Momo", "amount": 5200},
    {"date": "2081-06-02", "branch": "Baneshwor", "product": "Momo", "amount": 4800},
    {"date": "2081-06-02", "branch": "Lalitpur",  "product": "Tea",  "amount": 2900},
    {"date": "2081-06-03", "branch": "Baneshwor", "product": "Tea",  "amount": 4100},
]

print('\n--- One-way ---')
# Empty dictionary: branch -> total
totals = {}
for r in sales:
    # The branch of this row is the group name
    b = r["branch"]
    # Add this amount to that branch's total
    totals[b] = totals.get(b, 0) + r["amount"]
print(totals)

print('\n--- Two-way ---')
# Now group by branch AND product
pivot = {}
for r in sales:
    key = (r["branch"], r["product"])          # a tuple makes a two-way key
    # Add the amount to this combination
    pivot[key] = pivot.get(key, 0) + r["amount"]

# Print as a table; :10 and :5 set column widths
for (branch, product), amt in pivot.items():
    print(f"{branch:10} {product:5} {amt:>6,}")
# The grand total must equal the hand-worked 20,600
assert sum(pivot.values()) == 20600            # matches the hand check

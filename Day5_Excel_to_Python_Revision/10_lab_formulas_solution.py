"""SOLUTION: translate formulas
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

# 1. COUNTIF: how many Lalitpur rows
print(sum(1 for r in sales if r["branch"] == "Lalitpur"))
# 2. Largest amount among Tea rows
print(max(r["amount"] for r in sales if r["product"] == "Tea"))
# 3. AVERAGEIF: collect Momo amounts, then average them
momo = [r["amount"] for r in sales if r["product"] == "Momo"]
print(sum(momo) / len(momo))
# 4. Make a Bonus or - label for every row, then count the bonuses
flags = ["Bonus" if r["amount"] > 4000 else "-" for r in sales]
print(flags.count("Bonus"))

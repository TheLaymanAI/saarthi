"""SUMIF (slide 7)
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

# Loop version: shows every step
# Start the total at zero
total = 0
# Check every row of the sheet
for r in sales:
    if r["branch"] == "Baneshwor":    # filter
        total += r["amount"]          # sum
# Show the Baneshwor total
print(total)

# One-line version: same logic
print(sum(r["amount"] for r in sales if r["branch"] == "Baneshwor"))

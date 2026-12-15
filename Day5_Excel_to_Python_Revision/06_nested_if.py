"""Nested IF as a function (slide 12)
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

# One function replaces the nested IF formula
def sales_band(amount):
    # Highest band first
    if amount >= 5000:
        return "High"
    elif amount >= 3500:
        return "Medium"
    # Everything else
    return "Low"

assert sales_band(5000) == "High" and sales_band(3500) == "Medium"   # edge tests
# Add a 'band' column to every row and show it
for r in sales:
    r["band"] = sales_band(r["amount"])
    print(r["amount"], r["band"])

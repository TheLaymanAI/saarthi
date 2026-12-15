"""SUM, AVERAGE, MAX, MIN, COUNT (slide 6)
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

# Take only the 'amount' value from every row
amounts = [r["amount"] for r in sales]    # pull out one column
print(sum(amounts))                       # =SUM(D:D)
print(sum(amounts) / len(amounts))        # =AVERAGE(D:D)
print(max(amounts), min(amounts))         # =MAX  =MIN
print(len(amounts))                       # =COUNT(D:D)

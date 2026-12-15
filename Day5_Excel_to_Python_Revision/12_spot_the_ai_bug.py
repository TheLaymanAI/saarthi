"""Spot the AI bug (slide 27)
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

print('\n--- AI draft: is it right? ---')
# AI draft for =AVERAGEIF(B:B,"Baneshwor",D:D)
# This correctly adds the Baneshwor amounts...
total = sum(r["amount"] for r in sales if r["branch"] == "Baneshwor")
# BUG: ...but divides by ALL rows, not just the Baneshwor rows
average = total / len(sales)
print(round(average, 2))

print('\n--- Fixed: divide by the number of matches ---')
# Correct way: collect the matches first
picked = [r["amount"] for r in sales if r["branch"] == "Baneshwor"]
# Divide by the number of matches
print(round(sum(picked) / len(picked), 2))

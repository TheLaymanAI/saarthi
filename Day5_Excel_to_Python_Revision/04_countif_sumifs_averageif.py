"""COUNTIF, SUMIFS, AVERAGEIF (slides 8-9)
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

print('\n--- COUNTIF ---')
# COUNTIF: add 1 for every row that passes
# Count the rows where product is Tea
tea_rows = sum(1 for r in sales if r["product"] == "Tea")    # =COUNTIF(C:C,"Tea")
big_days = sum(1 for r in sales if r["amount"] > 4000)       # =COUNTIF(D:D,">4000")
print(tea_rows, big_days)

print('\n--- SUMIFS and AVERAGEIF ---')
# SUMIFS: join conditions with `and`
# Add amounts only where BOTH branch and product match
print(sum(r["amount"] for r in sales
          if r["branch"] == "Baneshwor" and r["product"] == "Tea"))

# AVERAGEIF: keep the matches, then divide by the number of MATCHES
# Collect the Baneshwor amounts
picked = [r["amount"] for r in sales if r["branch"] == "Baneshwor"]
# Sum of matches divided by number of matches
print(round(sum(picked) / len(picked), 2))

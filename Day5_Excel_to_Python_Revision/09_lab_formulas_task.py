"""LAB: translate formulas (slides 17-19)
"""

# ---- Setup (data/functions from an earlier example) ----
sales = [
    {"date": "2081-06-01", "branch": "Baneshwor", "product": "Tea",  "amount": 3600},
    {"date": "2081-06-01", "branch": "Lalitpur",  "product": "Momo", "amount": 5200},
    {"date": "2081-06-02", "branch": "Baneshwor", "product": "Momo", "amount": 4800},
    {"date": "2081-06-02", "branch": "Lalitpur",  "product": "Tea",  "amount": 2900},
    {"date": "2081-06-03", "branch": "Baneshwor", "product": "Tea",  "amount": 4100},
]

# Write the hand answer first.
# 1. COUNTIF(B:B,"Lalitpur")
# 2. MAX of Tea amounts
# 3. AVERAGEIF(C:C,"Momo",D:D)
# 4. IF(D2>4000,"Bonus","-") on every row, count bonuses

# Write your code here

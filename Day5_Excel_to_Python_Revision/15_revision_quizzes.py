"""Revision quizzes (slides 34-38)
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

print('\n--- Q2: True or False? ---')
# qty is text, price is a number
qty = "4"
price = 50
# Both sides of 'and' must be True
print(int(qty) * price == 200 and qty != 4)

print('\n--- Q3: number of different products ---')
# A set keeps each product once; len() counts them
print(len(set(r["product"] for r in sales)))

print('\n--- Q4: SUMIF for Lalitpur ---')
# Add the amounts of Lalitpur rows only
print(sum(r["amount"] for r in sales if r["branch"] == "Lalitpur"))

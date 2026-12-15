"""Text functions and dates (slides 15-16)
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

d = "2081-06-01"                       # Bikram Sambat date as text
# d[:4] is the year, d[5:7] is the month
print(d[:4], d[5:7], len(d), d.replace("-", "/"))
# split("-") cuts the text at each dash into three parts
year, month, day = d.split("-")
print(year, int(month))                # month 6 = Ashwin

# Empty dictionary: month -> total
monthly = {}
for r in sales:
    # First 7 characters of the date give year and month
    m = r["date"][:7]                  # "2081-06"
    # Add this row to its month
    monthly[m] = monthly.get(m, 0) + r["amount"]
print(monthly)

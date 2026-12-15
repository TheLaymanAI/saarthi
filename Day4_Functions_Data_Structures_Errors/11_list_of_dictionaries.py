"""List of dictionaries (slide 25)
"""

# Each dictionary is one row; the keys work like column names
records = [
    {"branch": "Baneshwor", "item": "Tea",  "amount": 3600},
    {"branch": "Lalitpur",  "item": "Momo", "amount": 5200},
    {"branch": "Baneshwor", "item": "Momo", "amount": 4800},
]
# Read values by column name
for row in records:
    print(row["branch"], row["amount"])
# Take the amount from every row and add them up
print(sum(r["amount"] for r in records))

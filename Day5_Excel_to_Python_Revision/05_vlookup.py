"""VLOOKUP with a dictionary (slides 10-11)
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

print('\n--- Lookup ---')
# The lookup table: branch -> manager name
managers = {"Baneshwor": "Sita Sharma", "Lalitpur": "Bikash Maharjan"}
# Go through every row, like dragging the formula down
for r in sales:
    r["manager"] = managers.get(r["branch"], "Unknown")   # adds a new column
# Check one row
print(sales[1]["branch"], "->", sales[1]["manager"])
# Count rows where no manager was found
print("Unknown rows:", sum(1 for r in sales if r["manager"] == "Unknown"))

print('\n--- Missing key ---')
# Show what happens when the key is not there
try:
    managers["Bhaktapur"]                      # [ ] crashes on a missing key
except KeyError as e:
    print("KeyError:", e)
print(managers.get("Bhaktapur", "Unknown"))    # like IFERROR(VLOOKUP(...))

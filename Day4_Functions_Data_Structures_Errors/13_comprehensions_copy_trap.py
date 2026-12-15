# """Comprehensions, nesting, copy trap (slides 32-34)
# """

# # ---- Setup (data/functions from an earlier example) ----
# orders = [450, 1200, 300, 1200, 800]

# print('\n--- Comprehension ---')
# # For each price p, add 13% VAT and collect the results in a new list
# with_vat = [round(p * 1.13, 2) for p in [100, 250, 400]]   # a loop in one line
# # Keep only the orders of 500 or more
# big = [o for o in orders if o >= 500]                      # with a filter
# print(with_vat, big)

# print('\n--- Dict of lists ---')
# # Each branch name holds a list of daily sales
# branch_sales = {"Baneshwor": [3600, 4200, 3900], "Lalitpur": [5200, 2900, 4100]}
# # Total and best day for every branch
# for branch, week in branch_sales.items():
#     print(branch, sum(week), max(week))
# # Add one more day to Lalitpur only
# branch_sales["Lalitpur"].append(4600)
# print(branch_sales["Lalitpur"])

print('\n--- Copy trap ---')
# Make one list
week1 = [3600, 4200]
week2 = week1             # NOT a copy: two labels, one list
# Adding through week2 also changes week1
week2.append(9999)
print(week1)
# Changing week3 does not affect week1
week3 = week1.copy()      # a real copy
week3.append(1)
print(week1, week3)

"""A table as a list of lists (slide 21)
"""

# Each inner list is one row: branch, item, amount
table = [
    ["Baneshwor", "Tea",  3600],
    ["Lalitpur",  "Momo", 5200],
    ["Baneshwor", "Momo", 4800],
]
print(table[1])          # one row
print(table[1][2])       # row 1, column 2
# The three values of each row go into three variables
for branch, item, amt in table:      # unpack each row
    print(branch, amt)

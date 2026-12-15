"""Comparisons and logic (slides 17-18)
"""

# Each comparison gives back True or False
print(5 == 5, "Tea" != "tea", 30 > 25, 60 >= 60)   # text is case-sensitive

# A bill amount and a yes/no (boolean) value
total = 1800
is_member = True
print(total >= 2000 or is_member)     # at least one is True
print(total >= 2000 and is_member)    # both must be True
print(not is_member)                  # flips the answer

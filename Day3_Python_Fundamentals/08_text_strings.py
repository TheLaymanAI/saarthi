"""f-strings, methods, indexing (slides 19-21)
"""

print('\n--- f-strings ---')
customer = "Ram"
amount = 1250.5
# f before the quotes lets us put variables inside { }
print(f"Dear {customer}, your bill is Rs {amount:,.2f}")
print(f"{customer} bought {3 * 2} plates")     # expressions work inside {}
# .1% multiplies by 100, keeps 1 decimal and adds the % sign
print(f"Share: {0.4567:.1%}")

print('\n--- String methods ---')
# Messy input: extra spaces and small letters
city = "  kathmandu "
clean = city.strip().title()      # chain: runs left to right
# len() counts the characters in the cleaned text
print(clean, len(clean))
print("momo".upper(), "Buff Momo".lower(), "buff-momo".replace("-", " "))
print("a,b,c".split(","))         # text -> list
print("momo" in "chicken momo")   # membership test

print('\n--- Indexing and slicing ---')
city = "POKHARA"
# Index 0 is the first letter, -1 is the last
print(city[0], city[-1])       # first and last
print(city[0:3], city[3:])     # slice: start included, stop excluded

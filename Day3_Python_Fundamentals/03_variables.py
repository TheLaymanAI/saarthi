"""Variables (slides 6-8)
"""

print('\n--- Tea shop ---')
# Store each value under a name so we can use it later
shop_name = "Didi ko Chiya Pasal"      # str
tea_price = 30                         # rupees per cup
cups_sold = 120
# Multiply the two stored values and keep the answer in a new variable
daily_income = tea_price * cups_sold   # right side runs first, then is stored
print(shop_name, "earned Rs", daily_income)

print('\n--- Reassignment ---')
# Reassignment: the label stays, the content changes
# Start with 2 kg of sugar
sugar_kg = 2
print(sugar_kg)
sugar_kg = 1.5               # used some
print(sugar_kg)
sugar_kg = sugar_kg + 5      # new delivery: read the OLD value, add 5, store back
print(sugar_kg)

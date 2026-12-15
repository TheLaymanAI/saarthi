"""Worked examples (slides 15-16)
"""

print('\n--- Tea shop profit ---')
# Inputs: what was sold and what it cost
cups = 120
price = 30
milk_litres = 4.5
milk_rate = 120          # Rs per litre
sugar_cost = 180

# Money coming in
revenue = cups * price
# Money going out: milk plus sugar
cost = milk_litres * milk_rate + sugar_cost
profit = revenue - cost                 # float, because 4.5 was a float
# Margin = how many rupees out of every 100 of revenue are profit
margin = profit / revenue * 100
print("Profit:", profit, "Margin %:", round(margin, 1))   # round only for display

print('\n--- VAT and discount ---')
# Add VAT first, then take the discount off the VAT-inclusive price
price = 1000
with_vat = price * 1.13                  # 13% VAT in Nepal
discounted = with_vat * (1 - 0.10)       # 10% off
print(round(with_vat, 2), round(discounted, 2))

print(0.1 + 0.2)                         # binary approximation, not your bug
print(round(0.1 + 0.2, 2) == 0.3)        # compare money after rounding

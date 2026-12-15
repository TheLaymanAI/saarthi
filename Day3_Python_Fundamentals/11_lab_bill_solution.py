"""SOLUTION: bill calculator
"""

# Two variables can be set on one line
plates, price = 3, 180
# Step 1: price of the food
subtotal = plates * price            # 540
# Step 2: add 10% service charge (multiply by 1.10)
with_service = subtotal * 1.10       # 594
# Step 3: add 13% VAT (multiply by 1.13)
total = with_service * 1.13          # add VAT
# :,.2f shows a thousands comma and 2 decimals
print(f"Total payable: Rs {total:,.2f}")   # Rs 671.22

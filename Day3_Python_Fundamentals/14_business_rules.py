"""Business rules, edges, nesting (slides 28-30)
"""

print('\n--- Free delivery ---')
order_total = 1800
is_member = True
# Free if the order is 2000 or more, OR a member orders 1500 or more
if order_total >= 2000 or (is_member and order_total >= 1500):
    print("Free delivery")
else:
    print("Delivery charge: Rs 100")

print('\n--- Delivery slabs ---')
# Rs 60 up to 3 km, Rs 100 up to 7 km, Rs 150 beyond
distance_km = 5            # test the EDGES: 3 and 7
# Check the smallest distance first, then the next slab
if distance_km <= 3:
    charge = 60
elif distance_km <= 7:
    charge = 100
else:
    charge = 150
# Show the distance and its charge
print(f"{distance_km} km -> Rs {charge}")

print('\n--- Nested if ---')
# Nest only when a second question depends on the first
is_open, stock = True, 0
# First question: is the shop open?
if is_open:
    # Second question, asked only if it is open: is there stock?
    if stock > 0:
        print("Sell")
    else:
        print("Out of stock")
else:
    print("Shop closed")

"""Refactor and assert (slides 12-14)
"""

# ---- Setup (data/functions from an earlier example) ----


def vat_inclusive(price, vat_rate=0.13):       # 0.13 is the DEFAULT
    """Return the price including VAT."""
    return round(price * (1 + vat_rate), 2)


print('\n--- delivery_charge() ---')


def delivery_charge(distance_km):
    """Rs 60 up to 3 km, 100 up to 7 km, else 150."""
    # Check the smallest distance first
    if distance_km <= 3:
        return 60
    elif distance_km <= 7:
        return 100
    return 150                      # return ends the function, no else needed


# Test the function with several distances, including the edges 3 and 7
for d in [2, 3, 5, 7, 12]:
    print(d, "km ->", delivery_charge(d))

print('\n--- assert ---')
# assert = "this must be true". Silent if right, loud if wrong.
# Each line is a test of one case
assert delivery_charge(3) == 60
assert delivery_charge(7) == 100
assert delivery_charge(7.1) == 150
assert vat_inclusive(1000) == 1130.0
# We reach this line only if every assert was true
print("All checks passed")

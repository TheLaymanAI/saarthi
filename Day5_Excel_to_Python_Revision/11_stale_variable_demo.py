"""Notebook discipline: stale values (slides 20-24)

In a notebook this happens when you re-run only one cell.
"""

# Set a price and work out the bill for 3 items
unit_price = 100
bill_total = unit_price * 3
print("bill_total:", bill_total)

# Change the price only
unit_price = 200                 # changed, but bill_total was NOT recalculated
print("unit_price:", unit_price, "| bill_total:", bill_total, "(stale)")

# Calculate again to get the correct value
bill_total = unit_price * 3      # run the calculation again
print("bill_total:", bill_total)

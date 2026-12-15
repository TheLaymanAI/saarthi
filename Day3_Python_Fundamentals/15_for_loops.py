"""for loops (slides 31-34)
"""

print('\n--- Weekly total ---')
daily_sales = [3600, 4200, 3900, 5100, 6400, 7200, 2800]   # Sun..Sat

# Keep a running total
total = 0                      # accumulator starts at zero
for sale in daily_sales:       # one round per item
    # Add the current day's sale to the total
    total += sale
print("Weekly total: Rs", total)
# len() gives the number of days
print("Average/day: Rs", round(total / len(daily_sales), 2))

print('\n--- Trace the loop ---')
total = 0
# Go through the first three sales one at a time
for sale in [3600, 4200, 3900]:
    # Remember the total before adding, so we can show the change
    before = total
    total += sale
    # :>5 right-aligns the number in a space 5 characters wide
    print(f"sale={sale}  before={before:>5}  after={total:>5}")

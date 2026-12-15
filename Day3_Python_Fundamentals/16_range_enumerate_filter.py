"""range, enumerate, filtering (slides 35-37)
"""

# ---- Setup (data/functions from an earlier example) ----
daily_sales = [3600, 4200, 3900, 5100, 6400, 7200, 2800]   # Sun..Sat

print('\n--- range ---')
# range(n) counts from 0 up to n-1; list() lets us see the numbers
print(list(range(5)), list(range(1, 6)))
# The third number is the step; a negative step counts backwards
print(list(range(0, 50, 10)), list(range(5, 0, -1)))

# Go through months 1 to 12
for month in range(1, 13):
    if month % 3 == 0:                 # every 3rd month
        print("Quarter ends: month", month)

print('\n--- enumerate ---')
days = ["Sun", "Mon", "Tue", "Wed"]
sales = [3600, 4200, 3900, 5100]
# enumerate gives the position i along with each day
for i, day in enumerate(days):         # position AND value
    # Use the position i to pick the matching sale
    print(i, day, sales[i])

print('\n--- Filter and count ---')
# Set the target and start the counter at zero
target, good_days = 5000, 0
# Check every day's sale
for sale in daily_sales:
    if sale > target:                  # filter
        good_days += 1                 # count
# Show the count after the loop has finished
print(good_days, "days beat the target")

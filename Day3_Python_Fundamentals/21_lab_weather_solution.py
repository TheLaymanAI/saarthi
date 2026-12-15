"""SOLUTION: Kathmandu weather
"""

# ---- Setup (data/functions from an earlier example) ----
temps = [18, 21, 25, 29, 31, 27, 22]   # one week, deg C

# Start the counters; assume day 1 is the hottest until we find a hotter one
total, hot_days, hottest, hottest_day = 0, 0, temps[0], 1
# Go through each temperature with its day number, counting from 1
for day, t in enumerate(temps, start=1):
    # Add to the total for the average
    total += t
    # Count the days above 25
    if t > 25:
        hot_days += 1
    # Found a hotter day: remember its temperature and day number
    if t > hottest:
        hottest, hottest_day = t, day

# Print the results
print(f"Average: {total / len(temps):.2f} deg C")
print("Days above 25:", hot_days)
print(f"Hottest: {hottest} deg C on day {hottest_day}")
print(f"Summary: {hot_days} of {len(temps)} days were above 25 deg C.")
# assert checks our loop answers against the built-in sum() and max()
assert total == sum(temps) and hottest == max(temps)   # cross-check

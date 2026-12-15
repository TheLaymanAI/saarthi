"""Day 3 in one cell (slides 31-33)
"""

# Day 3 in one cell
# Three days of sales
week = [3600, 4200, 2800]
# Counters for total money and good days
total, good = 0, 0
# Loop through the days
for s in week:
    # Every day adds to the total
    total += s
    # Above 4000 is good; below 3000 is slow
    if s > 4000:
        good += 1
    elif s < 3000:
        print("slow day:", s)
# Final summary
print(f"Rs {total:,}, {good} good")

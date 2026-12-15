"""Warm-up from Day 3 (slide 3)
"""

# Four days of sales
sales = [3600, 4200, 2800, 5100]
count = 0
# +1 for a good day (4000 or more), -1 for a slow day (below 3000)
for s in sales:
    if s >= 4000:
        count += 1
    elif s < 3000:
        count -= 1
# Show the final score
print(count)

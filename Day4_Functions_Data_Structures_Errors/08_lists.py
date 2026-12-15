"""Lists (slides 18-20)
"""

print('\n--- Basics ---')
# A list keeps items in order inside [ ]
orders = [450, 1200, 300, 1200]
orders.append(800)                  # add to the end
print(orders[0], orders[-1])        # first, last
print(orders[1:3])                  # positions 1 and 2
# len() = number of items
print(len(orders))

print('\n--- Methods ---')
# Built-in functions work on the whole list
print(sum(orders), max(orders), min(orders))
print(sorted(orders, reverse=True)[:3])    # top 3 (new list, original unchanged)
# count() = how many times a value appears; 'in' checks if it exists
print(orders.count(1200), 1200 in orders)

# Try more list methods without touching the original
demo = orders.copy()      # work on a copy
demo.insert(0, 99)        # add at a position
demo.remove(300)          # remove first 300
last = demo.pop()         # remove AND return the last
demo.sort()               # sorts in place
print(demo, "| popped:", last)

print('\n--- IndexError ---')
# Positions run from 0 (Sun) to 6 (Sat)
days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
print(days[1])                       # Mon, not Sun!
print(days[6], days[-1])             # both are Saturday
# Position 7 does not exist, so catch the error
try:
    print(days[7])
except IndexError as e:
    print("IndexError:", e)

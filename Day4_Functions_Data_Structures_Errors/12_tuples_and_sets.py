"""Tuples and sets (slides 26-27)
"""

print('\n--- Tuple ---')
# A tuple uses ( ) and is for values that should stay fixed
location = (27.7172, 85.3240)       # Kathmandu lat, lon
# The two values are split into two variables
lat, lon = location                 # unpacking
print(lat, lon)
# Try to change it, to show that Python does not allow it
try:
    location[0] = 28.2              # tuples cannot change
except TypeError as e:
    print("TypeError:", e)

print('\n--- Sets ---')
# A set uses { } and removes duplicates automatically
mon = {"Ram", "Sita", "Hari", "Ram"}
tue = {"Sita", "Gita", "Hari"}
print(mon)           # Ram only once
# & = intersection, | = union, - = difference
print(mon & tue)     # both days
print(mon | tue)     # either day
print(mon - tue)     # Monday only
# Sets have no order: the printed order may differ.

"""Multiple returns and scope (slides 10-11)
"""

print('\n--- Two values ---')
# One function that works out two answers
def week_summary(sales):
    total = sum(sales)
    average = total / len(sales)
    return total, round(average, 2)          # packed into a tuple

# The two returned values go into t and avg
t, avg = week_summary([3600, 4200, 3900, 5100])   # unpacked
print(f"Total Rs {t:,}, average Rs {avg:,}")

print('\n--- Local scope ---')
# 'price' is global: it is created outside any function
price = 500

def discount():
    cut = price * 0.1       # cut is LOCAL
    return price - cut

# Run the function and show the discounted price
print(discount())
# Try to use 'cut' outside the function
try:
    print(cut)              # cut vanished when the function returned
except NameError as e:
    print("NameError:", e)

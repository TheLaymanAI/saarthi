"""return vs print (slide 9)
"""

# This function only shows the total on screen
def total_print(p):
    print(sum(p))

# This function gives the total back to the caller
def total_return(p):
    return sum(p)

# x receives whatever the function returns (nothing here)
x = total_print([250, 180])      # shows 430 ...
print("x is", x)                 # ... but x is None
# y receives 430, so we can keep calculating with it
y = total_return([250, 180])
print("y after 10% off:", y * 0.9)

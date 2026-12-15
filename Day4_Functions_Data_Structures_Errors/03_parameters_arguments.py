"""Parameters vs arguments (slide 8)
"""

# plates and price are required; service is optional
def bill(plates, price, service=0.10):
    return round(plates * price * (1 + service), 2)   # round hides float noise

# Positional: values are matched by their order
print(bill(3, 180))                  # positional
# Keyword: values are matched by name, so order does not matter
print(bill(price=180, plates=3))     # keyword
print(bill(3, 180, service=0))       # override the default

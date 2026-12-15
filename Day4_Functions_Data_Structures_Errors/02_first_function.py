"""vat_inclusive() (slides 4-7)
"""

# def creates a function; nothing runs until we call it


def vat_inclusive(price, vat_rate=0.13):       # 0.13 is the DEFAULT
    """Return the price including VAT."""
    # Add VAT, round to 2 decimals and send the answer back
    return round(price * (1 + vat_rate), 2)


# Calling the function: the value in brackets goes into 'price'
print(vat_inclusive(1000))         # uses 13%
print(vat_inclusive(180))
print(vat_inclusive(1000, 0.1))    # VAT-exempt item
print(vat_inclusive.__doc__)      # shows the docstring

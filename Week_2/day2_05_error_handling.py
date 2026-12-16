"""Day 2 - try / except / else / finally and raise."""


def price_each(total, qty_text):
    """Show the price of one item."""
    try:                                   # risky code
        qty = int(qty_text)
        each = total / qty
    except ValueError:                     # text was not a number
        print("Please type a number.")
    except ZeroDivisionError:
        print("Quantity can't be zero.")
    else:                                  # runs only if no error
        print(f"Rs {each:.2f} each")
    finally:                               # always runs
        print("Thank you!")


def vat_inclusive(price, rate=0.13):
    """Raise a clear error instead of returning a wrong number."""
    if price < 0:
        raise ValueError(f"Price cannot be negative: {price}")
    if not 0 <= rate < 1:
        raise ValueError(f"VAT rate looks wrong: {rate}")
    return round(price * (1 + rate), 2)


def parse_amount(text, row_no):
    """Add the row number to the error; "from e" keeps the original cause."""
    try:
        return float(text)
    except ValueError as e:
        raise ValueError(f"Row {row_no}: amount {text!r} is not a number") from e


for q in ["3", "abc", "0"]:
    price_each(1500, q)

print(vat_inclusive(1000))

# The errors below are expected, so we catch them and keep running
try:
    vat_inclusive(-50)
except ValueError as e:
    print("Error:", e)

try:
    parse_amount("12OO", 7)        # letter O typed instead of zero
except ValueError as e:
    print("Error:", e)

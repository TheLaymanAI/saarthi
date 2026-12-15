"""Composing small functions (slides 15-16)
"""

# ---- Setup (data/functions from an earlier example) ----
def vat_inclusive(price, vat_rate=0.13):       # 0.13 is the DEFAULT
    """Return the price including VAT."""
    return round(price * (1 + vat_rate), 2)

print('\n--- Pipeline ---')
# Step 1: turn messy text like " Rs 1,200 " into a number
def clean_price(text):
    return float(text.replace("Rs", "").replace(",", "").strip())

# Step 3: turn a number back into neat money text
def fmt_rs(amount):
    return f"Rs {amount:,.2f}"

# Order of work: clean_price, then vat_inclusive (step 2), then fmt_rs
print(fmt_rs(vat_inclusive(clean_price(" Rs 1,200 "))))   # innermost runs first

print('\n--- Quiz: what is printed? ---')
def discount_if_big(price):
    # Only prices above 1000 get a value returned
    if price > 1000:
        return price * 0.9
    print("No discount")        # no return on this path -> None

# 500 is not above 1000, so x will be None
x = discount_if_big(500)
print(x)

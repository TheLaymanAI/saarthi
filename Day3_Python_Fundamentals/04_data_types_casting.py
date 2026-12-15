"""Data types and casting (slides 9-11)
"""

print('\n--- Types ---')
# type() tells us what kind of value this is: int, float, str, bool, NoneType
print(type(120), type(85.5), type("Sita"))
print(type(True), type(None))

print('\n--- Casting ---')
# Casting = converting a value to another type
qty_text = "12"              # data read from a CSV arrives as TEXT
qty = int(qty_text)          # now a number
# float() turns text into a decimal number
price = float("85.5")
label = str(1250)            # number -> text
# Now maths works on qty and price, and text joining works on label
print(qty * 2, price + 10, label + " rupees")
print(int(9.99))             # 9: int() cuts the decimals, it does not round

print('\n--- Predict: "30" + "20" ---')
# Both are in quotes, so Python treats them as text and sticks them together
print("30" + "20")             # + JOINS text
print(int("30") + int("20"))   # convert first to ADD numbers

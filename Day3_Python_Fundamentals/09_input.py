"""input() (slide 22)

Set ASK = True to type values live.
"""

# ASK decides whether we type the values or use the ready-made ones
ASK = False
# Take the name from the keyboard if ASK is True, otherwise use "Hari"
name = input("Customer name: ") if ASK else "Hari"
# input() gives text, so int() converts it to a number
cups = int(input("Cups: ")) if ASK else 4       # typing "four" raises ValueError
# Each cup costs Rs 30
print(f"{name} owes Rs {cups * 30}")

"""Nested loops and quick checks (slides 41-43)
"""

print('\n--- Nested loops ---')
branches = ["Baneshwor", "Lalitpur"]
days = ["Sun", "Mon", "Tue"]
for b in branches:                    # outer: 2 rounds
    for d in days:                    # inner: 3 rounds each time
        # end=" | " keeps the next print on the same line
        print(b, d, end=" | ")
    print()                           # new line after each branch

print('\n--- Quiz 1: 55, 30, 25 or 5? ---')
count = 0
# Numbers 1 to 10
for n in range(1, 11):
    # Even numbers are skipped, so only odd numbers get added
    if n % 2 == 0:
        continue
    # Add the odd number to the running total
    count += n
print(count)

print('\n--- Quiz 2: what text, what length? ---')
items = ["tea", "momo", "tea", "chowmein"]
# Start with empty text
label = ""
# Add one character to the text for every item
for item in items:
    if item == "tea":
        label += "T"
    else:
        label += "-"
# Show the text and how many characters it has
print(label, len(label))

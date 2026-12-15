"""Operators (slides 12-14)
"""

print('\n--- Momo plates ---')
# We have 135 momos and each plate holds 10
momos = 135
plates = momos // 10     # full plates
left = momos % 10        # leftover
# Show the number of full plates and the momos left over
print(plates, "plates,", left, "left")

# Start with 100, then add to the same variable
total = 100
total += 50              # shortcut for: total = total + 50
print(total, 6 / 2)      # note 3.0, not 3

print('\n--- Predict: 100 + 50 * 2 ---')
print(100 + 50 * 2)       # multiplication first (BODMAS)
print((100 + 50) * 2)     # brackets make your intention clear

"""while, break, continue (slides 38-40)

Infinite loop demo (do NOT leave running; stop with Ctrl + C):
    while balance > 0:
        print('Paying...')      # forgot: balance -= 1200
"""



# print('\n--- Loan loop ---')
# # Loan amount, and a counter for months
# balance = 5000
# month = 0
# # Keep repeating as long as money is still owed
# while balance > 0:
#     # balance -= 2200        # this line moves us toward the exit
#     # Count this month
#     print('trying', month)
#     month += 1
# print("Paid off in", month, "months")

# # ---- Setup (data/functions from an earlier example) ----
daily_sales = [3600, 4200, 3900, 5100, 6400, 7200, 2800]   # Sun..Sat

print('\n--- break and continue ---')
# Look at each sale and decide: skip it, stop, or print it
for sale in daily_sales:
    if sale < 3000:
        continue                    # skip this round only
    if sale > 7000:
        print("Record day:", sale)
        break                       # leave the loop completely
    # Reached only if neither continue nor break happened
    print("Normal day:", sale)

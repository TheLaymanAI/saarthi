"""SOLUTION: chiya pasal weekly report
"""

# ---- Setup (data/functions from an earlier example) ----
# Day names and sales are in matching order
days  = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
daily = [3600, 4200, 3900, 5100, 6400, 7200, 2800]
target = 5000

# Turns an amount into High, Medium or Low
def sales_band(amount):
    if amount >= 5000:
        return "High"
    elif amount >= 3500:
        return "Medium"
    return "Low"

# Total and daily average
total = sum(daily)
avg = round(total / len(daily), 2)
# Find the best and worst day names
best = days[daily.index(max(daily))]       # position of max -> day name
worst = days[daily.index(min(daily))]
# Keep the days whose sales are above the target
above = [d for d, s in zip(days, daily) if s > target]   # zip pairs the lists

# Count how many days fall in each band
band_count = {}
for s in daily:
    b = sales_band(s)                      # reuses the function defined above
    band_count[b] = band_count.get(b, 0) + 1

# Answer the question first, then the supporting numbers
print(f"Add a helper on {', '.join(above)}: each beat Rs {target:,}.")
print(f"Week: Rs {total:,} (avg Rs {avg:,}/day)")
print(f"Best {best}, worst {worst}")
print(band_count)

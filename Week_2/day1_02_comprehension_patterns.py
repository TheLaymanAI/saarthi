"""Day 1 - The four list comprehension patterns."""

# Pattern 1: transform every item (output has the same length as input)
names = [" ram", "SITA ", "hari"]
clean = [n.strip().title() for n in names]       # trim spaces, fix capitals
text_qty = ["12", "5", "30"]
qty = [int(q) for q in text_qty]                 # text -> integer
squares = [n ** 2 for n in range(1, 6)]
print(clean, qty, squares)

# Pattern 2: keep only what passes (the "if" goes at the END)
marks = [45, 82, 67, 91, 38]
passed = [m for m in marks if m >= 40]
orders = [450, 1200, 300, 1200, 800]
big = [o for o in orders if o >= 500]
words = ["momo", "", "tea", " "]
non_blank = [w for w in words if w.strip()]      # empty string counts as False
print(passed, big, non_blank)

# Pattern 3: filter AND transform (most common in data work)
big_with_vat = [round(o * 1.13) for o in orders if o >= 500]
print(big_with_vat)
emails = ["Sita@Gmail.com", "", "ram@ktm.np"]
clean_emails = [e.lower() for e in emails if "@" in e]
print(clean_emails)

# Pattern 4: if-else goes in FRONT (changes values, drops nothing)
result = ["Pass" if m >= 40 else "Fail" for m in marks]
print(result)
capped = [m if m <= 90 else 90 for m in marks]
print(capped)

# Note: [m for m in marks if m >= 40 else 0] is a SyntaxError,
# because an "else" is not allowed after the filter at the end.

# Quick check: positives doubled, negatives become 0
nums = [3, -1, 4, -1, 5]
out = [n * 2 if n > 0 else 0 for n in nums]
print(sum(out), len(out))                        # 24 5

"""Decisions (slides 24-26)
"""

print('\n--- Grades ---')
marks = 78                 # try 95, 60, 40 in class

# Python checks from top to bottom and runs only the FIRST true block
if marks >= 90:            # strictest check first
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:          # 78 stops here
    grade = "B+"
elif marks >= 60:
    grade = "B"
# else runs when none of the conditions above were true
else:
    grade = "C or below"

# Show the result
print(f"Marks {marks}: grade {grade}")

print('\n--- Trap: wrong order. Predict the grade for 95 ---')
marks = 95
# Wrong order: the easiest condition is checked first
if marks >= 60:        # already True for 95 ...
    grade = "B"
elif marks >= 90:      # ... so this is never checked
    grade = "A+"
print(grade)

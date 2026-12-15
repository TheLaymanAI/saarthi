"""Indentation is meaning (slide 27)
"""

print('\n--- Inside vs outside the if ---')
sales = 6000
# The indented lines run only when the condition is True
if sales > 5000:
    print("Great day")     # inside the if
    bonus = 500            # inside the if
print("Report done")       # outside: always runs

print('\n--- IndentationError ---')
# Show the IndentationError safely, without stopping the script
# A small piece of wrong code kept as text (the print is not indented)
bad_code = 'if sales > 5000:\nprint("Great day")'
# try: attempt something that may fail
try:
    # compile() checks the code without running it
    compile(bad_code, "demo", "exec")
# except: run this if that error happens; 'e' holds the details
except IndentationError as e:
    print("IndentationError:", e.msg)

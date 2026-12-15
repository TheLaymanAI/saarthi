"""Reading errors (slides 44-45)
"""

# Six common errors, triggered safely
# A dictionary: error name -> a line of code that causes it
examples = {
    "missing colon": "if 6 > 5 print('x')",
    "bad indent":    "if True:\nprint('x')",
    "typo in name":  "print(totl)",
    "mixed types":   "'Rs ' + 30",
    "bad value":     "int('thirty')",
    "divide by 0":   "100 / 0",
}
# Take each name and code pair
for label, code in examples.items():
    try:
        # exec() runs the code stored in the text
        exec(code)
    # Catch the error so the loop can continue to the next one
    except Exception as e:
        # type(e).__name__ is the error's name; :14 pads the label to line things up
        print(f"{label:14} -> {type(e).__name__}: {e}")

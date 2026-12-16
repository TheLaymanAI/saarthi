"""Day 2 - Reading a traceback (read it from the BOTTOM up).

This script crashes ON PURPOSE with ZeroDivisionError.
The last line says what happened; the deepest frame says where.
The real cause is upstream: load() returned no amounts.
"""


def load(path):
    """Pretend the file had no usable rows."""
    return []


def average(amounts):
    return sum(amounts) / len(amounts)     # fails when the list is empty


def main():
    print(average(load("data/bhadra.csv")))


main()

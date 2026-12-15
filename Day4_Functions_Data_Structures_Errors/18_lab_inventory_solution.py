"""SOLUTION: kirana inventory
"""

# Current stock: item -> quantity
stock = {"sugar": 20, "rice": 50, "oil": 8}

# Sell: only if we have enough
def sell(item, qty):
    # .get(item, 0) treats an unknown item as zero stock
    if stock.get(item, 0) < qty:
        print(f"Not enough {item}")
        return False
    # Reduce the stock and report success
    stock[item] -= qty
    return True

# Restock: add to the old quantity, or start from 0 for a new item
def restock(item, qty):
    stock[item] = stock.get(item, 0) + qty

# Return the names of items whose quantity is below the limit
def low_stock(limit=10):
    return [i for i, q in stock.items() if q < limit]

# Try the functions (; puts several statements on one line)
sell("oil", 3); sell("ghee", 1); restock("dal", 5)
# Check that oil and dal are the low items
assert low_stock() == ["oil", "dal"]
print("Stock:", stock)
print("Low stock:", low_stock())

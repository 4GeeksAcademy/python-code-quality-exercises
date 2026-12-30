# Write the number of the line of orders.py
LINES = {"D103": 0, "E501": 0, "F401": 0, "F841": 0, "I001": 0, "N802": 0}

# Write the codes of the rules, such as {"E501"}
SAFE_TO_FIX = set()

print(f"Rules found: {len([line for line in LINES.values() if line])}")
print(f"Ruff can fix: {len(SAFE_TO_FIX)}")

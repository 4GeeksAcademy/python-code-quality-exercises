# Write the number of the line of orders.py
LINES = {"D103": 22, "E501": 29, "F401": 3, "F841": 23, "I001": 3, "N802": 16}

# Write the codes of the rules, such as {"E501"}
SAFE_TO_FIX = {"F401", "I001"}

print(f"Rules found: {len([line for line in LINES.values() if line])}")
print(f"Ruff can fix: {len(SAFE_TO_FIX)}")

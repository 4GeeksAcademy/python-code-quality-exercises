class order_line:
    """One product of an order."""

    def __init__(self, name, amount, unitPrice):
        self.name = name
        self.amount = amount
        self.unit_price = unitPrice

    def TotalPrice(self):
        """Return the price of this line."""
        return round(self.amount * self.unit_price, 2)


def readLine(row):
    """Create a line from a row of the file."""
    LoafName = row["loafName"].capitalize()
    return order_line(LoafName, row["amount"], row["unitPrice"])


line = readLine({"loafName": "rye", "amount": 3, "unitPrice": 2.6})
print(f"{line.name}: {line.amount} x {line.unit_price} = {line.TotalPrice()}")

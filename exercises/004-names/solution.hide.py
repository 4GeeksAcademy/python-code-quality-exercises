class OrderLine:
    """One product of an order."""

    def __init__(self, name, amount, unit_price):
        self.name = name
        self.amount = amount
        self.unit_price = unit_price

    def total_price(self):
        """Return the price of this line."""
        return round(self.amount * self.unit_price, 2)


def read_line(row):
    """Create a line from a row of the file."""
    loaf_name = row["loafName"].capitalize()
    return OrderLine(loaf_name, row["amount"], row["unitPrice"])


line = read_line({"loafName": "rye", "amount": 3, "unitPrice": 2.6})
print(f"{line.name}: {line.amount} x {line.unit_price} = {line.total_price()}")

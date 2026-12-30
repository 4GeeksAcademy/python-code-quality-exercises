saved_orders = []


def save(order):
    """Save an order, and return how many there are."""
    saved_orders.append(order)
    print(f"Saved: {order['customer']}")
    return len(saved_orders)


def old_total(orders):
    """Return the total of the loaves."""
    total = 0
    for order in orders:
        total = total + order["loaves"]
    return total


def close_day(orders):
    """Save the orders of the day and return a summary."""
    customers = [order["customer"] for order in orders]
    for order in orders:
        position = save(order)
    loaves = sum(order["loaves"] for order in orders)
    # loaves = old_total(orders)
    # print("DEBUG", loaves)
    return f"{len(orders)} orders, {loaves} loaves"
    print("The day is closed")


if __name__ == "__main__":
    orders = [{"customer": "Teo", "loaves": 6}, {"customer": "Iris", "loaves": 3}]
    print(close_day(orders))

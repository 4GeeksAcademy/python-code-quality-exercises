saved_orders = []


def save(order):
    """Save an order, and return how many there are."""
    saved_orders.append(order)
    print(f"Saved: {order['customer']}")
    return len(saved_orders)


def close_day(orders):
    """Save the orders of the day and return a summary."""
    for order in orders:
        save(order)
    loaves = sum(order["loaves"] for order in orders)
    return f"{len(orders)} orders, {loaves} loaves"


if __name__ == "__main__":
    orders = [{"customer": "Teo", "loaves": 6}, {"customer": "Iris", "loaves": 3}]
    print(close_day(orders))

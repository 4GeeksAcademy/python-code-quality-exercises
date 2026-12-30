def find_order(orders, customer):
    for order in orders:
        if order["customer"] == customer:
            return order
    return None


def split_in_trays(loaves, size):
    """Split in trays."""
    return [loaves[start : start + size] for start in range(0, len(loaves), size)]


def discount(price, loaves):
    if loaves < 10:
        return 0
    return round(price * 0.1, 2)


orders = [{"customer": "Teo", "loaves": 6}, {"customer": "Iris", "loaves": 12}]
print(find_order(orders, "Iris"))
print(split_in_trays(["rye", "corn", "seed"], 2))
print(discount(20, 12))

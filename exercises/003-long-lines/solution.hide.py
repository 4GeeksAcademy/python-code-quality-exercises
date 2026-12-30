PRICES = {
    "white loaf": 1.8,
    "rye loaf": 2.6,
    "corn loaf": 2.4,
    "seed loaf": 3.0,
    "olive loaf": 3.2,
    "raisin loaf": 3.1,
}


def total(lines, members_discount):
    """Return the price of an order. From 10 loaves, members have a discount."""
    price = sum(PRICES[name] * amount for name, amount in lines)
    loaves = sum(amount for _, amount in lines)
    if loaves >= 10:
        price = price * (1 - members_discount)
    return round(price, 2)


def ready_message(customer, loaves, closing_time):
    """Return the message that a customer receives when the order is ready."""
    return (
        f"Hello, {customer}. Your order is ready: {loaves} loaves. "
        f"You can pick it up until {closing_time}, at the counter of the shop."
    )


print(f"Total: {total([('white loaf', 8), ('corn loaf', 4)], 0.1)}")
print(ready_message("Teo", 6, "20:00"))

import math
from collections import defaultdict

TRAY_SIZE = 6
ORDERS = ["Teo;rye;6", "Iris;corn;4", "Nora;rye;8", "Bilal;seed;6"]


def parse_order(text: str) -> dict[str, str | int]:
    """Return an order from a text such as "Teo;rye;6"."""
    customer, loaf, amount = text.split(";")
    return {"customer": customer, "loaf": loaf, "amount": int(amount)}


def count_loaves(orders: list[dict[str, str | int]]) -> dict[str, int]:
    """Return how many loaves of each type there are in all the orders."""
    loaves = defaultdict(int)
    for order in orders:
        loaves[str(order["loaf"])] += int(order["amount"])
    return dict(loaves)


def trays_text(amount: int) -> str:
    """Return the loaves and the trays that they need. A tray can be half empty."""
    trays = math.ceil(amount / TRAY_SIZE)
    word = "tray" if trays == 1 else "trays"
    return f"{amount} loaves, {trays} {word}"


def baking_list(texts: list[str]) -> str:
    """Return the list for the oven, with one line for each type of loaf."""
    orders = [parse_order(text) for text in texts]
    loaves = sorted(count_loaves(orders).items())
    return "\n".join(f"{loaf}: {trays_text(amount)}" for loaf, amount in loaves)


print(baking_list(ORDERS))

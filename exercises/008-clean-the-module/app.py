import os
from collections import defaultdict
import math
import json

TRAY_SIZE = 6
ORDERS = ["Teo;rye;6", "Iris;corn;4", "Nora;rye;8", "Bilal;seed;6"]


def parse_order(text: str) -> dict[str, str | int]:
    """Return an order from a text such as "Teo;rye;6"."""
    customer, loaf, amount = text.split(";")
    return {"customer": customer, "loaf": loaf, "amount": int(amount)}


def count_loaves(orders):
    Loaves = defaultdict(int)
    customers = []
    first = orders[0]
    for order in orders:
        Loaves[str(order["loaf"])] += int(order["amount"])
    return dict(Loaves)


def trays_text(amount):
    trays = math.ceil(amount / TRAY_SIZE)
    return f"{amount} loaves, {trays} tray" if trays == 1 else f"{amount} loaves, {trays} trays"


def BakingList(texts):
    return "\n".join(f"{loaf}: {trays_text(amount)}" for loaf, amount in sorted(count_loaves([parse_order(text) for text in texts]).items()))


print(BakingList(ORDERS))

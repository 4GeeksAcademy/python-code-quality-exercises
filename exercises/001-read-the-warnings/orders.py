"""Orders of the bakery."""

import json
from dataclasses import dataclass
import math


@dataclass
class Order:
    """One order of a customer."""

    customer: str
    loaves: int


def TraysNeeded(orders: list[Order]) -> int:
    """Return how many trays of 6 loaves the oven needs."""
    loaves = sum(order.loaves for order in orders)
    return math.ceil(loaves / 6)


def biggest(orders: list[Order]) -> Order:
    average = sum(order.loaves for order in orders) / len(orders)
    return max(orders, key=lambda order: order.loaves)


def label(order: Order) -> str:
    """Return the text of the label."""
    return f"{order.customer.upper()} has ordered {order.loaves} loaves, and they are picked up at the counter"

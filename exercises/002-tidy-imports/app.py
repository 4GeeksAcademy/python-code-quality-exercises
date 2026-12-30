from datetime import date
import random, math
from pathlib import Path
import json
from collections import Counter


def opening_day(year):
    """Return the first day of March of a year."""
    return date(year, 3, 1)


def trays(loaves):
    """Return how many trays of 6 loaves the oven needs."""
    return math.ceil(loaves / 6)


def most_ordered(names):
    """Return the product that appears the most times."""
    return Counter(names).most_common(1)[0][0]


print(f"Opening day: {opening_day(2027)}")
print(f"Trays: {trays(20)}")

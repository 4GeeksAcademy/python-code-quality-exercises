def total_loaves(amounts):
    """Return the sum of the loaves."""
    return sum(amounts)


def total_price(amounts, price):
    """Return the price of all the loaves."""
    return total_loaves(amounts) * price


def ticket(customer, total, note=None):
    """Return the text of the ticket, with the note if there is one."""
    text = f"{customer} pays {total}"
    if note is not None:
        text = f"{text} ({note})"
    return text


print(ticket("Teo", total_price([1, 2], "2.5")))
print(ticket("Iris", total_price([2], 2.5), "without seeds"))

"""Simple shop bill calculator (Week 4 - Code Design Principles)."""

import json


def load_config(path="config.json"):
    """Read the settings (tax, discount) from a JSON file."""
    with open(path) as file:
        return json.load(file)


def percent_of(amount, percent):
    """Return the given percent of an amount (used for tax and discount)."""
    return amount * percent / 100


def get_subtotal(items):
    """Add price x quantity for every item."""
    return sum(item["price"] * item["qty"] for item in items)


def get_discount(subtotal, config):
    """Give discount only if the subtotal reaches the discount limit."""
    if subtotal >= config["discount_limit"]:
        return percent_of(subtotal, config["discount_percent"])
    return 0


def get_tax(amount, config):
    """Calculate tax on the amount."""
    return percent_of(amount, config["tax_percent"])


def make_bill(items, config):
    """Combine all steps and return the final bill."""
    subtotal = get_subtotal(items)
    discount = get_discount(subtotal, config)
    tax = get_tax(subtotal - discount, config)
    total = subtotal - discount + tax
    return {
        "subtotal": round(subtotal, 2),
        "discount": round(discount, 2),
        "tax": round(tax, 2),
        "total": round(total, 2),
    }


def print_bill(bill):
    """Show the bill on the screen."""
    for name, value in bill.items():
        print(f"{name.capitalize():<10}: {value:>10.2f}")


if __name__ == "__main__":
    items = [
        {"name": "Pen", "price": 10, "qty": 20},
        {"name": "Notebook", "price": 60, "qty": 15},
    ]
    print_bill(make_bill(items, load_config()))

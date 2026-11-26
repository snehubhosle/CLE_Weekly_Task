from shop import get_discount, get_subtotal, get_tax, make_bill, percent_of

# Small settings used only for testing (so tests do not depend on config.json)
CONFIG = {"tax_percent": 5, "discount_percent": 10, "discount_limit": 1000}


def test_percent_of():
    assert percent_of(200, 10) == 20


def test_subtotal():
    items = [{"price": 10, "qty": 2}, {"price": 5, "qty": 4}]
    assert get_subtotal(items) == 40


def test_discount_given_when_subtotal_is_high():
    assert get_discount(2000, CONFIG) == 200


def test_no_discount_when_subtotal_is_low():
    assert get_discount(500, CONFIG) == 0


def test_tax():
    assert get_tax(1000, CONFIG) == 50


def test_make_bill_with_discount():
    items = [{"price": 100, "qty": 10}]
    bill = make_bill(items, CONFIG)
    assert bill == {"subtotal": 1000, "discount": 100, "tax": 45, "total": 945}


def test_make_bill_without_discount():
    items = [{"price": 100, "qty": 2}]
    bill = make_bill(items, CONFIG)
    assert bill["total"] == 210

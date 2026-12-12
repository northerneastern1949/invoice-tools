from decimal import Decimal

from invoice_tools.totals import invoice_total, line_total


def test_line_total_rounds_half_up():
    assert line_total(3, "19.995") == Decimal("59.99")


def test_line_total_applies_discount():
    assert line_total(4, "25.00", 10) == Decimal("90.00")


def test_invoice_total_adds_tax():
    lines = [(2, "10.00"), (1, "5.50", 20)]
    assert invoice_total(lines, "0.13") == Decimal("27.57")

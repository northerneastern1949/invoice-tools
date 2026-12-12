from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


def line_total(qty, unit_price, discount_pct=0):
    gross = Decimal(qty) * Decimal(str(unit_price))
    net = gross * (1 - Decimal(str(discount_pct)) / 100)
    return net.quantize(CENT, ROUND_HALF_UP)


def invoice_total(lines, tax_rate):
    subtotal = sum((line_total(*line) for line in lines), Decimal(0))
    tax = (subtotal * Decimal(str(tax_rate))).quantize(CENT, ROUND_HALF_UP)
    return subtotal + tax

from decimal import Decimal

import tomllib


def load_tax_rates(path):
    with open(path, "rb") as fh:
        data = tomllib.load(fh)
    return {region: Decimal(str(rate)) for region, rate in data["tax_rates"].items()}

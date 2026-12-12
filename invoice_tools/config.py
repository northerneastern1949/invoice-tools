from decimal import Decimal

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

def load_tax_rates(path):
    with open(path, "rb") as fh:
        data = tomllib.load(fh)
    return {region: Decimal(str(rate)) for region, rate in data["tax_rates"].items()}

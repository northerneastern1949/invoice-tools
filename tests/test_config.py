from decimal import Decimal

from invoice_tools.config import load_tax_rates


def test_load_tax_rates(tmp_path):
    path = tmp_path / "rates.toml"
    path.write_text('[tax_rates]\nON = 0.13\nAB = 0.05\n')
    assert load_tax_rates(path) == {"ON": Decimal("0.13"), "AB": Decimal("0.05")}

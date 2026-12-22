import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "mortgage-rate-monitor" / "scripts"))
import fetch_cdr_rates as f

def test_lvr_text():
    assert f.lvr_from_text("Low Rate Essentials - <= 50% LVR") == (None, 0.5)
    assert f.lvr_from_text("CLASSIC HOME LOAN VARIABLE 60-80 LVR PI") == (0.6, 0.8)
    assert f.lvr_from_text("no band here") == (None, None)

def test_lvr_tier_percent_and_fraction():
    assert f.lvr_band({"tiers": [{"unitOfMeasure": "PERCENT", "minimumValue": 70.01, "maximumValue": 80}]}) == (0.7001, 0.8)
    assert f.lvr_band({"tiers": [{"unitOfMeasure": "PERCENT", "minimumValue": 0, "maximumValue": 0.8}]}) == (0.0, 0.8)

def test_amount_tier():
    r = {"tiers": [{"unitOfMeasure": "DOLLAR", "minimumValue": 500000}]}
    assert not f.amount_ok(r, 450000) and f.amount_ok(r, 600000)

def test_restricted():
    assert f.RESTRICTED.search("First Home Buyer Special")
    assert f.RESTRICTED.search("Sustainable Upgrades Home Loan")
    assert not f.RESTRICTED.search("Basic Variable Home Loan")

def test_skill_uses_bundled_script():
    skill = Path(f.__file__).resolve().parents[1] / "SKILL.md"
    assert "scripts/fetch_cdr_rates.py" in skill.read_text()

def test_months():
    assert f.months("P12M") == 12 and f.months("P1Y") == 12 and f.months("") is None

def test_cashback_and_fees():
    d = {"features": [{"featureType": "CASHBACK_OFFER", "additionalValue": "3000",
                       "additionalInfo": "If you're buying your first home, you could get $3,000"},
                      {"featureType": "OTHER", "additionalInfo": "Refinance and get $2,000 cashback"}],
         "fees": [{"feeType": "PERIODIC", "amount": "395", "additionalValue": "P1Y"},
                  {"feeType": "PERIODIC", "amount": "8", "additionalValue": "P1M"},
                  {"feeType": "UPFRONT", "amount": "600"}]}
    cb = f.cashback_offers(d)
    assert cb[0]["amount"] == 3000 and cb[0]["first_home_buyer_only"]
    assert cb[1]["amount"] == 2000 and cb[1]["mentions_refinance"] and not cb[1]["first_home_buyer_only"]
    assert f.annual_fees(d) == 491.0

def test_cashback_range_takes_first_figure():
    d = {"features": [{"featureType": "CASHBACK_OFFER", "additionalValue": "2500 - 3000", "additionalInfo": ""}]}
    assert f.cashback_offers(d)[0]["amount"] == 2500

def test_fee_layout_v5():
    d = {"fees": [{"feeType": "PERIODIC", "feeMethodUType": "fixedAmount", "fixedAmount": {"amount": "395.00"}, "additionalValue": "P1Y"},
                  {"feeType": "UPFRONT", "feeMethodUType": "fixedAmount", "fixedAmount": {"amount": "600"}}]}
    assert f.annual_fees(d) == 395.0 and f.upfront_fees(d) == 600.0

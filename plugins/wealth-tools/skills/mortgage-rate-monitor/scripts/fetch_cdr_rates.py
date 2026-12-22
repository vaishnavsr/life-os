#!/usr/bin/env python3
"""Fetch advertised variable home-loan rates from Australian Open Banking (CDR)
public Product Reference Data. No authentication, no personal data.

Usage:
  python3 fetch_cdr_rates.py --purpose OWNER_OCCUPIED --repayment PRINCIPAL_AND_INTEREST \
      --lvr 0.80 --loan 500000 --out oo_pi.json [--brands "ANZ,Westpac,..."] [--top 25]

Output: JSON list of the lowest matching rates (one row per product/rate tier), sorted
by ranking rate: the advertised rate, or for introductory/honeymoon rates the 2-year
effective rate including the revert rate (so teaser rates don't top the list). Rows also
carry cashback offers and ongoing annual fees. Each row carries the lender, product, rate, comparison rate, LVR band,
eligibility flags and the source endpoint so every figure can be traced.
"""
import argparse, concurrent.futures as cf, json, re, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone

REGISTER = "https://api.cdr.gov.au/cdr-register/v1/banking/data-holders/brands/summary"
UA = "mortgage-rate-monitor/1.0 (+personal use)"
# Products whose names suggest restricted eligibility; flagged, not dropped.
RESTRICTED = re.compile(r"first home|fhb|green|eco|solar|construction|bridging|staff|employee|"
                        r"essential worker|professional|medical|doctor|nurse|police|teacher|"
                        r"reverse|equity release|smsf|business|"
                        r"company|trust|low doc|lo doc|specialist|line of credit|seniors|sustainab|defence|veteran|"
                        r"health professional|graduate|land only|off the plan", re.I)

def get(url, versions=(1,), timeout=25):
    """GET a CDR endpoint, negotiating x-v when the holder rejects the version."""
    tried = set()
    queue = list(versions)
    while queue:
        v = queue.pop(0)
        if v in tried:
            continue
        tried.add(v)
        req = urllib.request.Request(url, headers={"x-v": str(v), "x-min-v": "1",
                                                   "Accept": "application/json", "User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "ignore")
            m = re.search(r"max\s*=\s*(\d+)", body)
            if e.code == 406 and m:
                queue.insert(0, int(m.group(1)))
                continue
            if e.code == 406:
                # No hint given: walk the plausible version range.
                queue += [x for x in range(8, 0, -1) if x not in tried and x not in queue]
                continue
            raise
    raise RuntimeError(f"no supported version for {url}")

def brands():
    out, url = [], REGISTER
    while url:
        d = get(url)
        out += d.get("data", [])
        url = (d.get("links") or {}).get("next")
    seen, res = set(), []
    for b in out:
        base = (b.get("publicBaseUri") or "").rstrip("/")
        if base and base not in seen:
            seen.add(base)
            res.append((b["brandName"], base))
    return res

def products(base):
    url = f"{base}/cds-au/v1/banking/products?product-category=RESIDENTIAL_MORTGAGES&page-size=100"
    out = []
    while url:
        d = get(url, versions=(4, 3))
        out += d.get("data", {}).get("products", [])
        url = (d.get("links") or {}).get("next")
    return out

def detail(base, pid):
    return get(f"{base}/cds-au/v1/banking/products/{pid}", versions=(7, 6, 5, 4)).get("data", {})

def lvr_band(rate):
    lo, hi = None, None
    for t in rate.get("tiers") or []:
        unit = (t.get("unitOfMeasure") or "").upper()
        name = (t.get("name") or "").lower()
        if unit == "PERCENT" or "lvr" in name or "loan to value" in name:
            lo, hi = t.get("minimumValue"), t.get("maximumValue")
            def norm(x):
                if x is None: return None
                x = float(x)
                return round(x / 100 if x > 1.5 else x, 6)
            return norm(lo), norm(hi)
    return None, None

LVR_TXT = [
    re.compile(r"(\d{2}(?:\.\d+)?)\s*%?\s*(?:-|to)\s*(\d{2}(?:\.\d+)?)\s*%?\s*LVR", re.I),
    re.compile(r"(?:<=|<|≤|up to|max(?:imum)?|under|below)\s*(\d{2}(?:\.\d+)?)\s*%?\s*LVR", re.I),
    re.compile(r"LVR\s*(?:of\s*)?(?:<=|<|≤|up to|under|below)\s*(\d{2}(?:\.\d+)?)", re.I),
]

def lvr_from_text(text):
    m = LVR_TXT[0].search(text)
    if m:
        return float(m.group(1)) / 100, float(m.group(2)) / 100
    for rx in LVR_TXT[1:]:
        m = rx.search(text)
        if m:
            return None, float(m.group(1)) / 100
    return None, None

def amount_ok(rate, loan):
    for t in rate.get("tiers") or []:
        if (t.get("unitOfMeasure") or "").upper() == "DOLLAR":
            lo, hi = t.get("minimumValue"), t.get("maximumValue")
            if lo is not None and loan < float(lo): return False
            if hi is not None and loan > float(hi): return False
    return True

INTRO_TXT = re.compile(r"introductory|honeymoon|for the first \d+|first \d+ (?:months|years)|revert|"
                       r"discount period|special offer period", re.I)

def months(iso):
    """ISO-8601 duration like P12M / P1Y / P3M -> months (None if not parseable)."""
    m = re.fullmatch(r"P(\d+)([MYW])", (iso or "").strip().upper())
    if not m:
        return None
    n, u = int(m.group(1)), m.group(2)
    return n * 12 if u == "Y" else n if u == "M" else round(n / 4.345, 2)

def cashback_offers(d):
    """Cashback offers from product features (CASHBACK_OFFER, or OTHER/BONUS text mentioning cashback)."""
    out = []
    for x in d.get("features") or []:
        ft, info = x.get("featureType"), (x.get("additionalInfo") or "")
        if ft == "CASHBACK_OFFER" or (ft in ("OTHER", "BONUS_REWARDS") and re.search(r"cash\s?back", info, re.I)):
            m = re.search(r"\d[\d,]*(?:\.\d+)?", x.get("additionalValue") or "")
            amt = float(m.group(0).replace(",", "")) if m else None  # first figure, e.g. "2500 - 3000" -> 2500
            if not amt:
                m = re.search(r"\$\s?([\d,]{3,})", info)
                amt = float(m.group(1).replace(",", "")) if m else None
            out.append({"amount": amt,
                        "first_home_buyer_only": bool(re.search(r"first home", info, re.I)),
                        "mentions_refinance": bool(re.search(r"refinanc|switch", info, re.I)),
                        "info": info[:240], "uri": x.get("additionalInfoUri")})
    return out

def fee_amount(fee):
    """Fixed fee amount; handles both flat (v1-v4) and feeMethodUType (v5+) layouts."""
    amt = fee.get("amount")
    if amt is None:
        amt = (fee.get(fee.get("feeMethodUType") or "") or {}).get("amount")
    try:
        return float(amt) if amt is not None else None
    except ValueError:
        return None

def annual_fees(d):
    """Sum of periodic (ongoing) fees per year, e.g. package or monthly service fees."""
    total = 0.0
    for fee in d.get("fees") or []:
        if fee.get("feeType") == "PERIODIC":
            amt, m = fee_amount(fee), months(fee.get("additionalValue"))
            if amt and m:
                total += amt * 12 / m
    return round(total, 2)

def upfront_fees(d):
    """Sum of fixed upfront fees (establishment/application), useful for switching costs."""
    return round(sum(fee_amount(f) or 0 for f in d.get("fees") or [] if f.get("feeType") == "UPFRONT"), 2)

def scan_brand(name, base, a):
    rows, errs = [], []
    try:
        for p in products(base):
            if a.brands and not any(x.lower() in name.lower() for x in a.brands):
                continue
            try:
                d = detail(base, p["productId"])
            except Exception as e:
                errs.append(f"{name}/{p.get('name')}: {e}"); continue
            pname = d.get("name") or p.get("name", "")
            if re.search(r"\bfixed\b", pname, re.I):
                continue  # fixed products list a VARIABLE revert rate; not comparable
            restricted = bool(RESTRICTED.search(pname + " " + (d.get("description") or "")[:300]))
            elig = [e.get("eligibilityType") for e in d.get("eligibility") or []]
            cashback = cashback_offers(d)
            fees_pa = annual_fees(d)
            fees_up = upfront_fees(d)
            prod_rows = []
            for r in d.get("lendingRates") or []:
                if r.get("lendingRateType") not in ("VARIABLE", "INTRODUCTORY"):
                    continue
                if r.get("loanPurpose") and r["loanPurpose"] != a.purpose:
                    continue
                if r.get("repaymentType") and r["repaymentType"] != a.repayment:
                    continue
                lo, hi = lvr_band(r)
                if lo is None and hi is None:
                    lo, hi = lvr_from_text(" ".join([r.get("additionalInfo") or "", pname,
                                                     " ".join(t.get("name") or "" for t in r.get("tiers") or [])]))
                if hi is not None and a.lvr > hi + 1e-9: continue
                if lo is not None and a.lvr < lo - 1e-9: continue
                if not amount_ok(r, a.loan): continue
                try:
                    rate = float(r["rate"]); comp = float(r["comparisonRate"]) if r.get("comparisonRate") else None
                except Exception:
                    continue
                if rate <= 0.04 or rate >= 0.15: continue  # drops veteran/green/teaser outliers
                intro_m = months(r.get("additionalValue"))
                is_intro = (r.get("lendingRateType") == "INTRODUCTORY" or bool(intro_m)
                            or bool(INTRO_TXT.search(r.get("additionalInfo") or "")))
                prod_rows.append({
                    "lender": name, "product": pname, "productId": p["productId"],
                    "intro_rate": is_intro, "intro_months": intro_m,
                    "revert_rate_pct": None, "effective_2yr_pct": None,
                    "cashback": cashback, "annual_fees": fees_pa, "upfront_fees": fees_up,
                    "rate_pct": round(rate * 100, 2),
                    "comparison_pct": round(comp * 100, 2) if comp else None,
                    "lvr_min": lo, "lvr_max": hi,
                    "purpose": r.get("loanPurpose"), "repayment": r.get("repaymentType"),
                    "unspecified_terms": not (r.get("loanPurpose") and r.get("repaymentType")),
                    "restricted_hint": restricted or bool(set(elig) - {"NATURAL_PERSON", "RESIDENCY_STATUS", "MIN_AGE"}),
                    "eligibility": elig, "additional_info": (r.get("additionalInfo") or "")[:200],
                    "applicationUri": d.get("applicationUri"), "lastUpdated": d.get("lastUpdated"),
                    "source": f"{base}/cds-au/v1/banking/products/{p['productId']}",
                })
            # Revert rate = the product's highest ongoing (non-intro) variable rate for the same terms.
            ongoing = [x["rate_pct"] for x in prod_rows if not x["intro_rate"]]
            for x in prod_rows:
                if x["intro_rate"]:
                    x["revert_rate_pct"] = max(ongoing) if ongoing else None
                    if x["revert_rate_pct"] and x["intro_months"]:
                        m = min(x["intro_months"], 24)
                        x["effective_2yr_pct"] = round((x["rate_pct"] * m + x["revert_rate_pct"] * (24 - m)) / 24, 2)
            rows += prod_rows
    except Exception as e:
        errs.append(f"{name}: {e}")
    return rows, errs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--purpose", choices=["OWNER_OCCUPIED", "INVESTMENT"], required=True)
    ap.add_argument("--repayment", choices=["PRINCIPAL_AND_INTEREST", "INTEREST_ONLY"], required=True)
    ap.add_argument("--lvr", type=float, default=0.80, help="as a fraction, e.g. 0.75")
    ap.add_argument("--loan", type=float, default=500000)
    ap.add_argument("--brands", type=lambda s: [x.strip() for x in s.split(",") if x.strip()], default=None)
    ap.add_argument("--top", type=int, default=30)
    ap.add_argument("--out", default="-")
    ap.add_argument("--workers", type=int, default=16)
    a = ap.parse_args()
    t0 = time.time()
    bl = brands()
    rows, errs = [], []
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for r, e in ex.map(lambda b: scan_brand(b[0], b[1], a), bl):
            rows += r; errs += e
    def rank(x):
        if x["intro_rate"]:
            r = x["effective_2yr_pct"] or x["revert_rate_pct"] or x["rate_pct"] + 1.0  # unknown revert: rank last-ish
        else:
            r = x["rate_pct"]
        return (r, x["comparison_pct"] or 99)
    for x in rows:
        x["ranking_rate_pct"] = rank(x)[0]
    rows.sort(key=rank)
    # best row per lender+product
    seen, best = set(), []
    for r in rows:
        k = (r["lender"], r["product"])
        if k in seen: continue
        seen.add(k); best.append(r)
    BIG4 = ("anz", "commbank", "commonwealth", "nab", "national australia", "westpac")
    big4 = [r for r in best if any(b in r["lender"].lower() for b in BIG4) and "plus" not in r["lender"].lower()
            or r["lender"] == "ANZ Plus"]
    out = {
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "criteria": vars(a) | {"brands": a.brands},
        "brands_scanned": len(bl), "matching_products": len(best), "errors": len(errs),
        "error_sample": errs[:10], "seconds": round(time.time() - t0, 1),
        # Intro rates whose revert rate couldn't be worked out are left out here (still in lowest_any).
        "lowest_unrestricted": [r for r in best if not r["restricted_hint"]
                                and not (r["intro_rate"] and not r["revert_rate_pct"])][:a.top],
        "lowest_any": best[:a.top],
        "big4_lowest": sorted(big4, key=lambda x: x["ranking_rate_pct"])[:12],
        "big4_lowest_unrestricted": sorted([r for r in big4 if not RESTRICTED.search(r["product"])], key=lambda x: x["ranking_rate_pct"])[:12],
    }
    s = json.dumps(out, indent=2)
    (sys.stdout.write(s) if a.out == "-" else open(a.out, "w").write(s))
    print(f"\nscanned {len(bl)} brands, {len(best)} matching products, {len(errs)} errors, {out['seconds']}s", file=sys.stderr)

if __name__ == "__main__":
    main()

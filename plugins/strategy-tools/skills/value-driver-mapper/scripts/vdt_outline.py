"""Shared helpers for value driver tree outlines (JSON).

Outline format (schema "vdt-outline/1"):

{
  "schema": "vdt-outline/1",
  "title": "How <company> makes money",
  "company": "...", "country": "AU", "currency": "AUD",
  "scope": "company" | "focused",
  "variant": "commercial" | "funding",          # funding = not-for-profit / government
  "driving_variable": {"chosen": "...", "why": "...",
                       "rejected": [{"candidate": "...", "reason": "..."}]},
  "locator": ["Company EBIT", "Segment", "Focused root"],   # focused trees only
  "definitions": {"Cost to acquire": "what it costs to win one new customer"},  # plain-language
                                                             # definitions of terms and any abbreviation ("key" is the old name)
  "nutshell": {"problem": "...", "why_chosen": "...", "how_sustained": "...", "sources": ["..."]},
                                                             # strategy in a nutshell (company trees): see SKILL.md
  "example": true,                                           # only on the anonymised examples (no nutshell needed)
  "benchmark": BENCHMARK,                                    # see below
  "root": NODE
}

NODE:
  label      text without operator, brackets or unit
  op         "", "+", "-", "X" or "/"   (first child of a parent has ""; the root has "")
  unit       text for the brackets, e.g. "$", "#", "$ / MWh" ("" if none)
  open/close true if the label starts "[ " / ends " ]" (groups terms in a formula)
  kind       "metric" (default) | "prop_to" | "lever" | "question" | "stub"
             lever / question / prop_to nodes never take part in a formula
  key_driver true for the key volume driver (drawn bold italic)
  highlight  {"rank": 1, "why": "..."}  for the 3 to 5 biggest drivers
  fill       optional hex colour that groups revenue or cost types
  value, source, status ("reported" | "derived" | "estimated"), formula, note
             value is a plain number in the node's unit: money in whole dollars ($), never cents;
             the picture rounds it (2 significant figures) and adds k / m / bn
  children   list of NODE

BENCHMARK (see references/benchmarking.md for the method):
  period         "FY2023 to FY2025"
  peers          [{"name": "...", "why": "why it is comparable", "caveat": "size, mix or definition gap"}]
  metrics        list of METRIC (2 to 4: the per-unit result and the biggest drivers)
  sources_tried  list of sources searched, kept even when they found nothing
  not_possible   text: why no benchmark could be done at all (use instead of metrics)
  partial        text: what is missing when only part could be done

METRIC:
  label, unit    e.g. "Restaurant-level profit / restaurant", "US$ k"
  node           label of the tree node it measures (so the reader can find it)
  better         "higher" | "lower"
  definition     the formula every company's figure follows, e.g. "AUV X restaurant-level margin"
  comparability  any difference in definition, period or currency between companies
  company        list of FIGURE, one per year (3 to 5 years)
  peers          {"Peer name": [FIGURE, ...]}  (at least the latest year)

FIGURE: {"year": "2025", "value": 788, "source": "...", "status": "reported" | "derived" | "estimated",
         "formula": "for derived figures", "note": "optional"}
"""
import json
from statistics import median

SCHEMA = "vdt-outline/1"
OPS = ("+", "-", "X", "/")
KINDS = ("metric", "prop_to", "lever", "question", "stub")


def load(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    if d.get("schema") != SCHEMA:
        raise SystemExit(f"{path}: expected schema {SCHEMA!r}")
    return d


def node_text(n):
    """Display text of a node: operator, bracket, label, unit, bracket."""
    s = ""
    if n.get("op"):
        s += n["op"] + " "
    if n.get("open"):
        s += "[ "
    s += n.get("label", "")
    if n.get("unit"):
        s += f" ({n['unit']})"
    if n.get("close"):
        s += " ]"
    return s


def round_sig(x, sig=2):
    """Round to `sig` significant figures (2 by default: 0.1253 -> 0.13, 17.9e6 -> 18e6)."""
    if x == 0:
        return 0.0
    from math import floor, log10
    return round(x, -int(floor(log10(abs(x)))) + (sig - 1))


def short_num(x, sig=2, money=False):
    """A readable number: 2 significant figures below 100 (0.1253 -> 0.13), whole numbers from
    100 to 9,999 (712, 2,450), and 2 significant figures with k / m / bn from 10,000 (17.9m -> 18m).
    Money below $1 keeps two decimals (0.2 -> 0.20)."""
    x = float(x)
    a = abs(x)
    if a >= 1e4:
        r = round_sig(x, sig)
        for div, suf in ((1e9, "bn"), (1e6, "m"), (1e3, "k")):
            if abs(r) >= div:
                return f"{round_sig(r / div, sig):g}{suf}"
    if a >= 100:
        return f"{round(x):,.0f}"
    r = round_sig(x, sig)
    if money and abs(r) < 1:
        from math import floor, log10
        dec = max(2, sig - 1 - int(floor(log10(abs(r))))) if r else 2
        t = f"{r:.{dec}f}"
        while t.endswith("0") and len(t.split(".")[1]) > 2:
            t = t[:-1]
        return t
    return f"{r:g}"


def money_unit(unit):
    return (unit or "").strip().startswith("$")


def value_text(n):
    """What the box shows under the label: the rounded value, with $ or % where the unit says so.
    "~" marks a figure that was worked out or estimated, or that rounding changed. The source and
    status stay in the JSON (and the Freeplane note)."""
    v = n.get("value")
    if v is None or v == "":
        return ""
    if isinstance(v, str):
        return v
    unit = (n.get("unit") or "").strip()
    sig = int(n.get("sig", 2))
    txt = short_num(v, sig, money_unit(unit))
    if unit == "%":
        txt += "%"
    elif money_unit(unit):
        txt = ("-$" + txt[1:]) if txt.startswith("-") else "$" + txt
    fv = float(v)
    shown = round(fv) if 100 <= abs(fv) < 1e4 else round_sig(fv, sig)
    approx = n.get("status") in ("derived", "estimated") or abs(shown - fv) > 1e-12 * max(1.0, abs(fv))
    return ("~" if approx else "") + txt


def metric_text(v, unit, sig=3):
    """A benchmark figure: 3 significant figures (so close peers stay distinguishable), with $ or %."""
    if v is None:
        return "n/a"
    txt = short_num(v, sig, money_unit(unit))
    unit = (unit or "").strip()
    if unit == "%":
        return txt + "%"
    if money_unit(unit):
        return ("-$" + txt[1:]) if txt.startswith("-") else "$" + txt
    return txt


def definitions(outline):
    return outline.get("definitions") or outline.get("key") or {}


def walk(n, depth=0):
    yield n, depth
    for c in n.get("children", []):
        yield from walk(c, depth + 1)


def in_formula(n):
    return n.get("kind", "metric") == "metric"


def _per_unit_split(n):
    """True if n = number of units X result per unit (in either order)."""
    kids = [c for c in n.get("children", []) if in_formula(c)]
    if len(kids) != 2 or kids[1].get("op") != "X":
        return False
    per = [k for k in kids if "/" in k.get("label", "") or " per " in f" {k.get('label', '').lower()} "]
    return len(per) == 1


def _split_reached(n, depth=0):
    """The root, or every segment under it (up to two levels of + or - sums), splits into units X per unit."""
    if _per_unit_split(n):
        return True
    segs = [c for c in n.get("children", []) if in_formula(c)]
    return depth < 2 and bool(segs) and all(_split_reached(c, depth + 1) for c in segs)


def check(outline):
    """Mechanical part of the self-check. Returns a list of problems (empty if clean)."""
    problems = []
    dv = outline.get("driving_variable") or {}
    if not dv.get("chosen"):
        problems.append("no driving variable recorded")
    elif not dv.get("rejected"):
        problems.append("driving variable was not tested against alternatives (no 'rejected' list)")
    root = outline["root"]
    if outline.get("scope") == "focused" and not outline.get("locator"):
        problems.append("focused tree has no locator up to company profit")
    if outline.get("scope", "company") == "company" and not _split_reached(root):
        problems.append("the root (or each segment) should split first into number of units X EBIT (or result) "
                        "per unit, then break the per-unit result into its drivers (rule 2)")
    for n, depth in walk(root):
        kind = n.get("kind", "metric")
        if kind not in KINDS:
            problems.append(f"{n.get('label')!r}: unknown kind {kind!r}")
        kids = [c for c in n.get("children", []) if in_formula(c)]
        for i, c in enumerate(kids):
            op = c.get("op", "")
            if i == 0 and op and not c.get("open") and depth >= 0 and op in ("X", "/"):
                problems.append(f"{c.get('label')!r}: first child should not start with {op!r}")
            if i > 0 and op not in OPS:
                problems.append(f"{c.get('label')!r}: missing operator (child {i + 1} of {n.get('label')!r})")
        if kind == "metric" and n is not root and not n.get("unit") and n.get("children"):
            pass  # parents may omit a unit when it is obvious from the children
        if kind == "metric" and not n.get("children") and not n.get("unit") and not n.get("label", "").endswith("?"):
            problems.append(f"{n.get('label')!r}: leaf has no unit")
        if n.get("value") and not (n.get("source") and n.get("status")):
            problems.append(f"{n.get('label')!r}: value without source and status")
        if kind in ("lever", "question") and n.get("children"):
            problems.append(f"{n.get('label')!r}: levers and questions must be leaves")
        # brackets must balance within each sibling set
        depth_b = 0
        for c in kids:
            depth_b += bool(c.get("open"))
            depth_b -= bool(c.get("close"))
            if depth_b < 0:
                problems.append(f"{n.get('label')!r}: closing bracket without an opening one")
                depth_b = 0
        if depth_b:
            problems.append(f"{n.get('label')!r}: bracket opened but not closed")
    problems += plain_language_problems(outline)
    if (outline.get("scope", "company") == "company" and not outline.get("example")
            and not all((outline.get("nutshell") or {}).get(k) for k in ("problem", "why_chosen", "how_sustained"))):
        problems.append("no strategy in a nutshell: add nutshell.problem, why_chosen and how_sustained (SKILL.md, output 1)")
    hl = [n for n, _ in walk(root) if n.get("highlight")]
    if hl and not 3 <= len(hl) <= 5:
        problems.append(f"{len(hl)} highlighted drivers; aim for 3 to 5")
    problems += benchmark_problems(outline)
    return problems


# ---------------------------------------------------------------- plain language and units

CENT_UNITS = {"c", "cents", "¢", "c / unit"}


def plain_language_problems(outline):
    """One money unit ($) across the tree, no scaled money units, and every abbreviation defined."""
    import re
    probs = []
    defined = " ".join(list(definitions(outline).keys())).lower()
    units = set()
    seen = set()
    for n, _ in walk(outline["root"]):
        u = (n.get("unit") or "").strip()
        units.add(u)
        if u.lower() in CENT_UNITS or u.lower().startswith("c /"):
            probs.append(f"{n.get('label')!r}: unit {u!r}: write money in $ throughout (e.g. 0.13 with unit $, not 12.53 cents)")
        if u in ("$m", "$k", "$bn", "$M", "$B"):
            probs.append(f"{n.get('label')!r}: unit {u!r}: use $ and give the full number; the picture adds k, m or bn")
        for tok in re.findall(r"\b[A-Z][A-Z&]{1,}\b", n.get("label", "")):
            if tok.lower() not in defined and tok not in seen:
                seen.add(tok)
                probs.append(f"{tok!r} (in {n.get('label')!r}) isn't in definitions: spell it out in plain words or define it")
    return probs


# ---------------------------------------------------------------- benchmarking

TOL = 0.01   # changes within 1% count as flat or level


def _series(figs):
    out = []
    for f in figs or []:
        try:
            out.append((str(f["year"]), float(f["value"])))
        except (KeyError, TypeError, ValueError):
            continue
    return sorted(out)


def _direction(latest, base, better):
    """+1 if latest is better than base by more than TOL, -1 if worse, 0 if within TOL."""
    if base == 0:
        return 0
    rel = (latest - base) / abs(base)
    if better == "lower":
        rel = -rel
    return 1 if rel > TOL else -1 if rel < -TOL else 0


def history_trend(figs, better):
    """Latest year against the average of the earlier years in the window."""
    s = _series(figs)
    if len(s) < 2:
        return None
    base = sum(v for _, v in s[:-1]) / (len(s) - 1)
    latest = s[-1][1]
    return {"dir": _direction(latest, base, better), "latest_year": s[-1][0], "latest": latest,
            "base": base, "change": (latest - base) / abs(base) if base else 0.0, "years": [y for y, _ in s]}


QUADRANT = {
    (1, 1): "Leading and improving: protect the lead.",
    (1, -1): "Ahead of the pack but slipping: check whether peers are slipping too (sector disruption) or the lead is eroding.",
    (-1, 1): "Turnaround in progress: behind peers but improving on its own history.",
    (-1, -1): "Under pressure on both counts: behind peers and worse than its own history.",
}


def assess_metric(m):
    """Compare one metric with the company's history and with peers. Returns a dict for reports.

    Works with whatever exists: with one company year there is no history trend but peers can
    still be compared; with one peer there is a comparison but no median-based quadrant."""
    better = m.get("better", "higher")
    s = _series(m.get("company"))
    hist = history_trend(m.get("company"), better)
    res = {"label": m.get("label", ""), "unit": m.get("unit", ""), "better": better, "history": hist,
           "latest_year": None, "latest": None, "peer_year": None, "peer_median": None, "peer_n": 0,
           "peers_used": [], "position": None, "gap": None, "quadrant": None, "peer_trends": {}}
    if not s:
        return res
    year, latest = s[-1]
    res.update(latest_year=year, latest=latest)
    vals = {}
    for name, figs in (m.get("peers") or {}).items():
        ps = dict(_series(figs))
        if year in ps:
            vals[name] = ps[year]
        t = history_trend(figs, better)
        if t:
            res["peer_trends"][name] = t["dir"]
    if vals:
        med = median(vals.values())
        res.update(peer_year=year, peer_median=med, peer_n=len(vals), peers_used=sorted(vals),
                   position=_direction(latest, med, better),
                   gap=(latest - med) / abs(med) if med else 0.0)
    p, h = res["position"], (hist["dir"] if hist else None)
    if res["peer_n"] >= 2 and h is not None:
        if p and h:
            res["quadrant"] = QUADRANT[(p, h)]
        elif p == 0 and h:
            res["quadrant"] = "Level with peers, " + ("improving on its history." if h > 0 else "worse than its history.")
        elif h == 0 and p:
            res["quadrant"] = ("Ahead of" if p > 0 else "Behind") + " peers, flat against its history."
        else:
            res["quadrant"] = "Level with peers and flat against its history."
    elif p is not None:
        who = f"{res['peers_used'][0]} (the only peer with a figure)" if res["peer_n"] == 1 else "the peer median"
        side = {1: "Ahead of", 0: "Level with", -1: "Behind"}[p]
        hist_txt = ("; " + {1: "improving on", 0: "flat against", -1: "worse than"}[h] + " its history") if h is not None else "; no history to compare"
        res["quadrant"] = f"{side} {who}{hist_txt}. No quadrant: too little data."
    return res


def benchmark_problems(outline):
    """Mechanical checks on the benchmark block."""
    b = outline.get("benchmark")
    if not b:
        return ["no benchmark recorded: add benchmark.metrics, or benchmark.not_possible with the sources tried "
                "(see references/benchmarking.md)"]
    problems = []
    if b.get("not_possible"):
        if not b.get("sources_tried") and "worked example" not in b["not_possible"].lower():
            problems.append("benchmark.not_possible given without sources_tried: list what was searched")
        return problems
    metrics = b.get("metrics") or []
    if not metrics:
        return ["benchmark has no metrics and no not_possible reason"]
    if not b.get("peers"):
        problems.append("benchmark has no peers list (name and why each is comparable)")
    for m in metrics:
        lab = m.get("label", "?")
        if m.get("better") not in ("higher", "lower"):
            problems.append(f"benchmark metric {lab!r}: set better to 'higher' or 'lower'")
        if not m.get("definition"):
            problems.append(f"benchmark metric {lab!r}: no definition (the formula every company follows)")
        figs = list(m.get("company") or [])
        for pf in (m.get("peers") or {}).values():
            figs += list(pf or [])
        for f in figs:
            if not (f.get("source") and f.get("status")):
                problems.append(f"benchmark metric {lab!r} {f.get('year')}: figure without source and status")
            if f.get("status") == "derived" and not f.get("formula"):
                problems.append(f"benchmark metric {lab!r} {f.get('year')}: derived figure without its formula")
        if len(_series(m.get("company"))) < 3 and not b.get("partial"):
            problems.append(f"benchmark metric {lab!r}: fewer than 3 years of company history (say why in benchmark.partial)")
        r = assess_metric(m)
        if r["peer_n"] < 2 and not b.get("partial"):
            problems.append(f"benchmark metric {lab!r}: fewer than 2 peers with a figure for the latest year "
                            "(find more, or say why in benchmark.partial)")
    return problems
